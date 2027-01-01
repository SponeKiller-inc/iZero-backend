from app.application.constants.use_case import UseCase
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.exceptions.user import UserCustomerNotFoundError
from app.application.security.authorize import authorize
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class VerifyUserCustomer:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
        """
        self.user_customer_repository = user_customer_repository

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_VERIFY_USER_CUSTOMER,
    )
    def execute(self, dto: UserCustomerIn) -> None:
        """
        Verify the customer is assigned to the user

        Args:
            dto: DTO carrying user id and customer id

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
        """
        user_customer = self.user_customer_repository.get(
            dto.user_id,
            dto.customer_id,
        )

        if user_customer is None:
            raise UserCustomerNotFoundError(
                "Customer is not assigned to user"
            )
