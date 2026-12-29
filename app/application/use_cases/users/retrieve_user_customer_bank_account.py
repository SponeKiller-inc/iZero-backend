from app.application.constants.use_case import UseCase
from app.application.dto.bank.retrieve_bank_account import (
    RetrieveBankAccountOut,
)
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class RetrieveUserCustomerBankAccount:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        retrieve_customer_bank_account: RetrieveCustomerBankAccount,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            retrieve_customer_bank_account: Retrieve customer bank account
                use-case
        """
        self.user_customer_repository = user_customer_repository
        self.retrieve_customer_bank_account = retrieve_customer_bank_account

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMER_BANK_ACCOUNT,
    )
    def execute(self, dto: UserCustomerIn) -> RetrieveBankAccountOut:
        """
        Retrieve bank account of the user's customer

        Args:
            dto: DTO carrying user id and customer id

        Returns:
            The customer's bank account with its bank

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
            CustomerBankAccountNotFoundError: If the customer has no bank
                account
            BankAccountNotFoundError: If the assigned bank account does not
                exist
            BankNotFoundError: If the account's bank does not exist
        """
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )

        return self.retrieve_customer_bank_account.execute(dto.customer_id)
