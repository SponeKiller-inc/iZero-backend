from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer import CustomerOut
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customers import (
    RetrieveCustomers,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class RetrieveUserCustomers:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        retrieve_customers: RetrieveCustomers,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            retrieve_customers: Retrieve customers use-case
        """
        self.user_customer_repository = user_customer_repository
        self.retrieve_customers = retrieve_customers

    @authorize(
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMERS,
    )
    def execute(self, user_id: int) -> list[CustomerOut]:
        """
        Retrieve the active customers assigned to the user

        Args:
            user_id: User ID

        Returns:
            The user's customers, empty list if the user has none
        """
        user_customers = self.user_customer_repository.get_by_user_id(user_id)

        return self.retrieve_customers.execute(
            [user_customer.customer_id for user_customer in user_customers]
        )
