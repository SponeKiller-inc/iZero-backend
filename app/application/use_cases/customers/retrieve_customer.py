from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer import CustomerOut
from app.application.exceptions.customer import (
    CustomerInactiveError,
    CustomerNotFoundError,
)
from app.application.security.authorize import authorize
from app.domain.customers.repositories.customer import CustomerRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCustomer:

    def __init__(self, customer_repository: CustomerRepository) -> None:
        """
        Initialize use-case

        Args:
            customer_repository: Customer repository
        """
        self.customer_repository = customer_repository

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE)
    def execute(self, customer_id: int) -> CustomerOut:
        """
        Retrieve an active customer

        Args:
            customer_id: Customer ID

        Returns:
            The customer

        Raises:
            CustomerNotFoundError: If the customer does not exist
            CustomerInactiveError: If the customer has been disabled
        """
        customer = self.customer_repository.get(customer_id)

        if customer is None:
            raise CustomerNotFoundError("Customer does not exist")

        if not customer.is_active:
            raise CustomerInactiveError("Customer is inactive")

        return CustomerOut(id=customer.id, is_active=customer.is_active)
