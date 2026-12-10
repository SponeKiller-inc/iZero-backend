from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer import CustomerOut
from app.application.security.authorize import authorize
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.domain.customers.entities.customer import Customer
from app.domain.customers.repositories.customer import CustomerRepository
from app.domain.shared.constants.entity_type import EntityType


class CreateCustomer:

    def __init__(
        self,
        customer_repository: CustomerRepository,
        retrieve_customer: RetrieveCustomer,
    ) -> None:
        """
        Initialize use-case

        Args:
            customer_repository: Customer repository
            retrieve_customer: Retrieve customer use-case
        """
        self.customer_repository = customer_repository
        self.retrieve_customer = retrieve_customer

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_CREATE)
    def execute(self) -> CustomerOut:
        """
        Create a new active customer; every call creates another customer
        with its own ID

        Returns:
            The created customer

        Raises:
            CustomerNotFoundError: If the created customer cannot be read back
            CustomerInactiveError: If the created customer is not active
        """
        customer = self.customer_repository.save(Customer.create())

        return self.retrieve_customer.execute(customer.id)
