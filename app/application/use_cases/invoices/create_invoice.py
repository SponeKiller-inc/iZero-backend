from app.application.constants.use_case import UseCase
from app.application.dto.invoice.create_invoice import (
    CreateInvoiceIn,
    CreateInvoiceOut,
)
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.exceptions.invoice import (
    CurrencyNotFoundError,
    InvoiceSupplierIncompleteError,
    InvoiceValidationError,
    VatRateNotFoundError,
)
from app.application.ports.time_provider import TimeProvider
from app.application.security.authorize import authorize
from app.application.use_cases.invoices.build_invoice_party import (
    BuildInvoiceParty,
)
from app.application.use_cases.users.retrieve_user_bank_account import (
    RetrieveUserBankAccount,
)
from app.application.use_cases.users.retrieve_user_customer_person import (
    RetrieveUserCustomerPerson,
)
from app.application.use_cases.users.retrieve_user_person import (
    RetrieveUserPerson,
)
from app.domain.invoices.entities.invoice import Invoice
from app.domain.invoices.entities.invoice_buyer import InvoiceBuyer
from app.domain.invoices.entities.invoice_line import InvoiceLine
from app.domain.invoices.entities.invoice_payment_details import (
    InvoicePaymentDetails,
)
from app.domain.invoices.entities.invoice_supplier import InvoiceSupplier
from app.domain.invoices.exceptions import invoice as invoice_errors
from app.domain.invoices.repositories.currency import CurrencyRepository
from app.domain.invoices.repositories.invoice import InvoiceRepository
from app.domain.invoices.repositories.invoice_buyer import (
    InvoiceBuyerRepository,
)
from app.domain.invoices.repositories.invoice_line import (
    InvoiceLineRepository,
)
from app.domain.invoices.repositories.invoice_payment_details import (
    InvoicePaymentDetailsRepository,
)
from app.domain.invoices.repositories.invoice_supplier import (
    InvoiceSupplierRepository,
)
from app.domain.invoices.repositories.vat_rate import VatRateRepository
from app.domain.invoices.value_objects.party_address import PartyAddress
from app.domain.shared.constants.entity_type import EntityType


class CreateInvoice:

    def __init__(
        self,
        invoice_repository: InvoiceRepository,
        invoice_supplier_repository: InvoiceSupplierRepository,
        invoice_buyer_repository: InvoiceBuyerRepository,
        invoice_payment_details_repository: InvoicePaymentDetailsRepository,
        invoice_line_repository: InvoiceLineRepository,
        vat_rate_repository: VatRateRepository,
        currency_repository: CurrencyRepository,
        time_provider: TimeProvider,
        retrieve_user_person: RetrieveUserPerson,
        retrieve_user_bank_account: RetrieveUserBankAccount,
        retrieve_user_customer_person: RetrieveUserCustomerPerson,
        build_invoice_party: BuildInvoiceParty,
    ) -> None:
        """
        Initialize use-case

        Args:
            invoice_repository: Invoice repository
            invoice_supplier_repository: Invoice supplier repository
            invoice_buyer_repository: Invoice buyer repository
            invoice_payment_details_repository: Invoice payment details
                repository
            invoice_line_repository: Invoice line repository
            vat_rate_repository: VAT rate repository
            currency_repository: Currency repository
            time_provider: Time provider
            retrieve_user_person: Retrieve user person use-case
            retrieve_user_bank_account: Retrieve user bank account use-case
            retrieve_user_customer_person: Retrieve user customer person
                use-case
            build_invoice_party: Build invoice party use-case
        """
        self.invoice_repository = invoice_repository
        self.invoice_supplier_repository = invoice_supplier_repository
        self.invoice_buyer_repository = invoice_buyer_repository
        self.invoice_payment_details_repository = (
            invoice_payment_details_repository
        )
        self.invoice_line_repository = invoice_line_repository
        self.vat_rate_repository = vat_rate_repository
        self.currency_repository = currency_repository
        self.time_provider = time_provider
        self.retrieve_user_person = retrieve_user_person
        self.retrieve_user_bank_account = retrieve_user_bank_account
        self.retrieve_user_customer_person = retrieve_user_customer_person
        self.build_invoice_party = build_invoice_party

    @authorize(EntityType.INVOICES, UseCase.INVOICES_CREATE)
    def execute(self, dto: CreateInvoiceIn) -> CreateInvoiceOut:
        """
        Create an invoice issued by the user to one of their customers

        Args:
            dto: DTO carrying the invoice data

        Returns:
            The number assigned to the invoice

        Raises:
            CurrencyNotFoundError: If the currency is not in the catalogue
            VatRateNotFoundError: If a VAT rate is not in the catalogue
            InvoiceSupplierIncompleteError: If the user has no person or no
                bank account
            InvoiceValidationError: If the data violate the invoice rules
            PersonNotFoundError: If the assigned person or its details do not exist
            BankAccountNotFoundError: If the assigned bank account does not exist
            BankNotFoundError: If the account's bank does not exist
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerPersonNotFoundError: If the customer has no person
            PersonNotFoundError: If the assigned person or its type-specific
                details do not exist
        """
        currency = self.currency_repository.get(dto.currency_id)

        if currency is None:
            raise CurrencyNotFoundError("Currency does not exist")

        vat_rates = {
            vat_rate.id: vat_rate
            for vat_rate in self.vat_rate_repository.get_all()
        }

        if any(line.vat_rate_id not in vat_rates for line in dto.lines):
            raise VatRateNotFoundError("VAT rate does not exist")

        user_person = self.retrieve_user_person.execute(dto.user_id)
        bank_account = self.retrieve_user_bank_account.execute(dto.user_id)

        if user_person is None or bank_account is None:
            raise InvoiceSupplierIncompleteError(
                "User has no person or bank account"
            )

        supplier = self.build_invoice_party.execute(user_person)
        buyer = self.build_invoice_party.execute(
            self.retrieve_user_customer_person.execute(
                UserCustomerIn(
                    user_id=dto.user_id,
                    customer_id=dto.customer_id,
                )
            )
        )

        try:
            invoice = self.invoice_repository.save(
                Invoice.create(
                    user_id=dto.user_id,
                    customer_id=dto.customer_id,
                    last_number=self.invoice_repository.get_last_number(
                        dto.user_id
                    ),
                    issue_date=dto.issue_date,
                    due_date=dto.due_date,
                    today=self.time_provider.now().date(),
                    currency=currency,
                )
            )
            self.invoice_supplier_repository.save(
                InvoiceSupplier.create(
                    invoice_id=invoice.id,
                    name=supplier.name,
                    registration_number=supplier.registration_number,
                    vat_number=supplier.vat_number,
                    address=PartyAddress(
                        street=supplier.address.street,
                        city=supplier.address.city,
                        postal_code=supplier.address.postal_code,
                        country=supplier.address.country,
                    ),
                )
            )
            self.invoice_buyer_repository.save(
                InvoiceBuyer.create(
                    invoice_id=invoice.id,
                    name=buyer.name,
                    registration_number=buyer.registration_number,
                    vat_number=buyer.vat_number,
                    address=PartyAddress(
                        street=buyer.address.street,
                        city=buyer.address.city,
                        postal_code=buyer.address.postal_code,
                        country=buyer.address.country,
                    ),
                )
            )
            self.invoice_payment_details_repository.save(
                InvoicePaymentDetails.create(
                    invoice_id=invoice.id,
                    bank_name=bank_account.bank.name,
                    account_prefix=bank_account.account_prefix,
                    account_number=bank_account.account_number,
                    bank_code=bank_account.bank.code,
                    iban=bank_account.iban,
                )
            )
            lines = [
                self.invoice_line_repository.save(
                    InvoiceLine.create(
                        invoice_id=invoice.id,
                        description=line.description,
                        quantity=line.quantity,
                        unit=line.unit,
                        unit_price=line.unit_price,
                        vat_rate=vat_rates[line.vat_rate_id],
                    )
                )
                for line in dto.lines
            ]
            invoice.calculate_totals(lines)
        except invoice_errors.InvoiceValidationError as e:
            raise InvoiceValidationError from e

        invoice = self.invoice_repository.save(invoice)

        return CreateInvoiceOut(number=invoice.number)
