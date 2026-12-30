from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer import CustomerOut
from app.application.security.authorize import authorize
from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.domain.shared.constants.entity_type import EntityType
from app.domain.users.entities.user_customer import UserCustomer
from app.domain.users.repositories.user_customer import (
    UserCustomerRepository,
)


class CreateUserCustomer:

    def __init__(
        self,
        user_customer_repository: UserCustomerRepository,
        create_customer: CreateCustomer,
    ) -> None:
        """
        Initialize use-case

        Args:
            user_customer_repository: User customer repository
            create_customer: Create customer use-case
        """
        self.user_customer_repository = user_customer_repository
        self.create_customer = create_customer

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_CREATE_USER_CUSTOMER)
    def execute(self, user_id: int) -> CustomerOut:
        """
        Create a new customer and assign it to the user

        Args:
            user_id: User ID

        Returns:
            The created customer

        Raises:
            CustomerNotFoundError: If the created customer cannot be read back
            CustomerInactiveError: If the created customer is not active
        """
        customer = self.create_customer.execute()

        user_customer = UserCustomer.assign(
            user_id=user_id,
            customer_id=customer.id,
        )

        self.user_customer_repository.save(user_customer)

        return customer
