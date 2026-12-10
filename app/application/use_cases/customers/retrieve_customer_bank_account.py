from app.application.constants.use_case import UseCase
from app.application.dto.bank.retrieve_bank_account import (
    RetrieveBankAccountOut,
)
from app.application.exceptions.customer import (
    CustomerBankAccountNotFoundError,
)
from app.application.security.authorize import authorize
from app.application.use_cases.banks.retrieve_bank_account import (
    RetrieveBankAccount,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.domain.customers.repositories.customer_bank_account import (
    CustomerBankAccountRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCustomerBankAccount:

    def __init__(
        self,
        customer_bank_account_repository: CustomerBankAccountRepository,
        retrieve_customer: RetrieveCustomer,
        retrieve_bank_account: RetrieveBankAccount,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_bank_account_repository: Customer bank account repository
            retrieve_customer: Retrieve customer use-case
            retrieve_bank_account: Retrieve bank account use-case
        """
        self.customer_bank_account_repository = (
            customer_bank_account_repository
        )
        self.retrieve_customer = retrieve_customer
        self.retrieve_bank_account = retrieve_bank_account

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_BANK_ACCOUNT)
    def execute(self, customer_id: int) -> RetrieveBankAccountOut:
        """
        Retrieve the customer's bank account with its bank

        Args:
            customer_id: Customer ID

        Returns:
            The customer's bank account

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerBankAccountNotFoundError: If the customer has no bank
                account
            BankAccountNotFoundError: If the assigned bank account does not
                exist
            BankNotFoundError: If the account's bank does not exist
        """
        customer = self.retrieve_customer.execute(customer_id)

        customer_bank_account = (
            self.customer_bank_account_repository.get_by_customer_id(
                customer.id
            )
        )

        if customer_bank_account is None:
            raise CustomerBankAccountNotFoundError(
                "Customer has no bank account"
            )

        return self.retrieve_bank_account.execute(
            customer_bank_account.bank_account_id
        )
