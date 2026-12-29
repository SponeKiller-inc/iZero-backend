from app.application.constants.use_case import UseCase
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.application.use_cases.customers.disable_customer import (
    DisableCustomer,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class DeleteUserCustomer:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        disable_customer: DisableCustomer,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            disable_customer: Disable customer use-case
        """
        self.user_customer_repository = user_customer_repository
        self.disable_customer = disable_customer

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_DELETE_USER_CUSTOMER,
    )
    def execute(self, dto: UserCustomerIn) -> None:
        """
        Delete the user's customer; it is only disabled, not removed

        Args:
            dto: DTO carrying user id and customer id

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer is already disabled
        """
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )

        self.disable_customer.execute(dto.customer_id)
