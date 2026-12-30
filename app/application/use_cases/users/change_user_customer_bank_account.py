from app.application.constants.use_case import UseCase
from app.application.dto.bank.retrieve_bank_account import (
    RetrieveBankAccountOut,
)
from app.application.dto.user.user_customer_bank_account import (
    UserCustomerBankAccountIn,
)
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class ChangeUserCustomerBankAccount:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        change_customer_bank_account: ChangeCustomerBankAccount,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            change_customer_bank_account: Change customer bank account use-case
        """
        self.user_customer_repository = user_customer_repository
        self.change_customer_bank_account = change_customer_bank_account

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_CHANGE_USER_CUSTOMER_BANK_ACCOUNT,
    )
    def execute(self, dto: UserCustomerBankAccountIn) -> RetrieveBankAccountOut:
        """
        Change bank account of the user's customer

        Args:
            dto: DTO carrying user id and customer id with the bank account

        Returns:
            The changed bank account with its bank

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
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
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_bank_account.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )

        return self.change_customer_bank_account.execute(
            dto.customer_bank_account
        )
