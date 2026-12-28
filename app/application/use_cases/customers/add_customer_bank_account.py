from app.application.constants.use_case import UseCase
from app.application.dto.bank.retrieve_bank_account import (
    RetrieveBankAccountOut,
)
from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)
from app.application.exceptions.customer import (
    CustomerBankAccountAlreadyExistsError,
)
from app.application.security.authorize import authorize
from app.application.use_cases.banks.add_bank_account import AddBankAccount
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.domain.customers.entities.customer_bank_account import (
    CustomerBankAccount,
)
from app.domain.customers.repositories.customer_bank_account import (
    CustomerBankAccountRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class AddCustomerBankAccount:

    def __init__(
        self,
        customer_bank_account_repository: CustomerBankAccountRepository,
        retrieve_customer: RetrieveCustomer,
        add_bank_account: AddBankAccount,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_bank_account_repository: Customer bank account repository
            retrieve_customer: Retrieve customer use-case
            add_bank_account: Add bank account use-case
        """
        self.customer_bank_account_repository = (
            customer_bank_account_repository
        )
        self.retrieve_customer = retrieve_customer
        self.add_bank_account = add_bank_account

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_BANK_ACCOUNT)
    def execute(self, dto: CustomerBankAccountIn) -> RetrieveBankAccountOut:
        """
        Add bank account to the customer; a customer can have only one bank
        account

        Args:
            dto: DTO carrying customer id and bank account data

        Returns:
            The added bank account with its bank

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerBankAccountAlreadyExistsError: If the customer already has
                a bank account
            BankNotFoundError: If bank is not in the catalogue
            BankAccountNotFoundError: If the added bank account cannot be read
                back
            BankAccountValidationError: If bank account details vaiolates
                business rules
        """
        customer = self.retrieve_customer.execute(dto.customer_id)

        repository = self.customer_bank_account_repository

        if repository.get_by_customer_id(customer.id) is not None:
            raise CustomerBankAccountAlreadyExistsError(
                "Customer already has a bank account"
            )

        bank_account = self.add_bank_account.execute(dto.bank_account)

        customer_bank_account = CustomerBankAccount.assign(
            customer_id=customer.id,
            bank_account_id=bank_account.id,
        )

        repository.save(customer_bank_account)

        return bank_account
