from app.application.constants.use_case import UseCase
from app.application.dto.bank.retrieve_bank_account import (
    RetrieveBankAccountOut,
)
from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)
from app.application.exceptions.customer import (
    CustomerBankAccountNotFoundError,
)
from app.application.security.authorize import authorize
from app.application.use_cases.banks.change_bank_account import (
    ChangeBankAccount,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.domain.customers.repositories.customer_bank_account import (
    CustomerBankAccountRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class ChangeCustomerBankAccount:

    def __init__(
        self,
        customer_bank_account_repository: CustomerBankAccountRepository,
        retrieve_customer: RetrieveCustomer,
        change_bank_account: ChangeBankAccount,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_bank_account_repository: Customer bank account repository
            retrieve_customer: Retrieve customer use-case
            change_bank_account: Change bank account use-case
        """
        self.customer_bank_account_repository = (
            customer_bank_account_repository
        )
        self.retrieve_customer = retrieve_customer
        self.change_bank_account = change_bank_account

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_BANK_ACCOUNT)
    def execute(self, dto: CustomerBankAccountIn) -> RetrieveBankAccountOut:
        """
        Change details of the customer's bank account

        Args:
            dto: DTO carrying customer id and changed bank account data

        Returns:
            The changed bank account with its bank

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerBankAccountNotFoundError: If the customer has no bank
                account
            BankAccountNotFoundError: If the assigned bank account does not
                exist
            BankNotFoundError: If bank is not in the catalogue
            BankAccountValidationError: If bank account details vaiolates
                business rules
        """
        customer = self.retrieve_customer.execute(dto.customer_id)

        customer_bank_account = (
            self.customer_bank_account_repository.get_by_customer_id(
                customer.id
            )
        )

        if customer_bank_account is None:
            raise CustomerBankAccountNotFoundError(
                "Customer has no bank account"
            )

        return self.change_bank_account.execute(
            customer_bank_account.bank_account_id,
            dto.bank_account,
        )
