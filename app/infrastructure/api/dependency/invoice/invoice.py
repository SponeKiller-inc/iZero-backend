from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.ports.document_printer import DocumentPrinter
from app.application.use_cases.banks.retrieve_bank_account import (
    RetrieveBankAccount,
)
from app.application.use_cases.invoices.build_invoice_party import (
    BuildInvoiceParty,
)
from app.application.use_cases.invoices.create_invoice import CreateInvoice
from app.application.use_cases.invoices.retrieve_invoice import RetrieveInvoice
from app.application.use_cases.invoices.retrieve_invoice_document import (
    RetrieveInvoiceDocument,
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
from app.infrastructure.api.dependency.user.customers.person import (
    get_retrieve_user_customer_person,
)
from app.infrastructure.api.dependency.user.person import (
    get_retrieve_user_person,
)
from app.infrastructure.config import settings
from app.infrastructure.database.session import get_db
from app.infrastructure.providers.print_module import (
    PrintModuleDocumentPrinter,
)
from app.infrastructure.repositories.address.country import (
    AlchemyCountryRepository,
)
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.bank.bank_account import (
    AlchemyBankAccountRepository,
)
from app.infrastructure.repositories.invoice.invoice import (
    AlchemyInvoiceRepository,
)
from app.infrastructure.repositories.invoice.invoice_buyer import (
    AlchemyInvoiceBuyerRepository,
)
from app.infrastructure.repositories.invoice.invoice_line import (
    AlchemyInvoiceLineRepository,
)
from app.infrastructure.repositories.invoice.invoice_payment_details import (
    AlchemyInvoicePaymentDetailsRepository,
)
from app.infrastructure.repositories.invoice.invoice_supplier import (
    AlchemyInvoiceSupplierRepository,
)
from app.infrastructure.repositories.lookup.currency import (
    AlchemyCurrencyRepository,
)
from app.infrastructure.repositories.lookup.vat_rate import (
    AlchemyVatRateRepository,
)
from app.infrastructure.repositories.user.user_bank_account import (
    AlchemyUserBankAccountRepository,
)
from app.infrastructure.services.time_provider import SystemTimeProvider


def get_document_printer() -> DocumentPrinter:
    return PrintModuleDocumentPrinter(
        base_url=settings.print_module_url,
        request_timeout_seconds=settings.print_module_request_timeout_seconds,
    )


def get_create_invoice(
    db: Session = Depends(get_db),
    retrieve_user_person: RetrieveUserPerson = Depends(
        get_retrieve_user_person
    ),
    retrieve_user_customer_person: RetrieveUserCustomerPerson = Depends(
        get_retrieve_user_customer_person
    ),
) -> CreateInvoice:
    return CreateInvoice(
        AlchemyInvoiceRepository(db),
        AlchemyInvoiceSupplierRepository(db),
        AlchemyInvoiceBuyerRepository(db),
        AlchemyInvoicePaymentDetailsRepository(db),
        AlchemyInvoiceLineRepository(db),
        AlchemyVatRateRepository(db),
        AlchemyCurrencyRepository(db),
        SystemTimeProvider(),
        retrieve_user_person,
        RetrieveUserBankAccount(
            AlchemyUserBankAccountRepository(db),
            RetrieveBankAccount(
                AlchemyBankRepository(db),
                AlchemyBankAccountRepository(db),
            ),
        ),
        retrieve_user_customer_person,
        BuildInvoiceParty(AlchemyCountryRepository(db)),
    )


def get_retrieve_invoice(db: Session = Depends(get_db)) -> RetrieveInvoice:
    return RetrieveInvoice(
        AlchemyInvoiceRepository(db),
        AlchemyInvoiceSupplierRepository(db),
        AlchemyInvoiceBuyerRepository(db),
        AlchemyInvoicePaymentDetailsRepository(db),
        AlchemyInvoiceLineRepository(db),
    )


def get_retrieve_invoice_document(
    document_printer: DocumentPrinter = Depends(get_document_printer),
    retrieve_invoice: RetrieveInvoice = Depends(get_retrieve_invoice),
) -> RetrieveInvoiceDocument:
    return RetrieveInvoiceDocument(document_printer, retrieve_invoice)
