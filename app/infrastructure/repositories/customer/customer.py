from app.domain.customers.entities.customer import Customer
from app.infrastructure.models.customer.customers import CustomerModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyCustomerRepository(BaseAlchemyRepository):
    def get(self, customer_id: int) -> Customer | None:
        """
        Get customer by ID

        Args:
            customer_id: Customer ID

        Returns:
            Customer if found, else None
        """

        customer_model = (
            self.db
                .query(CustomerModel)
                .filter(CustomerModel.id == customer_id)
                .first()
        )

        if customer_model is None:
            return None

        return self._to_entity(customer_model)

    def get_by_ids(self, customer_ids: list[int]) -> list[Customer]:
        """
        Get customers by IDs

        Args:
            customer_ids: Customer IDs

        Returns:
            Customers ordered by ID, missing ones are left out
        """

        customer_models = (
            self.db
                .query(CustomerModel)
                .filter(CustomerModel.id.in_(customer_ids))
                .order_by(CustomerModel.id)
                .all()
        )

        return [
            self._to_entity(customer_model)
            for customer_model in customer_models
        ]

    def save(self, customer: Customer) -> Customer:
        """
        Save new or existing customer

        Args:
            customer: Customer entity to save

        Returns:
            Saved customer entity
        """

        if customer.id is None:
            return self._insert(customer)
        else:
            return self._update(customer)

    def _insert(self, customer: Customer) -> Customer:
        customer_model = CustomerModel(is_active=customer.is_active)
        self.db.add(customer_model)
        self.db.flush()
        self.db.refresh(customer_model)

        return self._to_entity(customer_model)

    def _update(self, customer: Customer) -> Customer:
        customer_model = (
            self.db
                .query(CustomerModel)
                .filter(CustomerModel.id == customer.id)
                .first()
        )

        customer_model.is_active = customer.is_active

        self.db.flush()
        self.db.refresh(customer_model)

        return self._to_entity(customer_model)

    @staticmethod
    def _to_entity(customer_model: CustomerModel) -> Customer:
        return Customer(
            id=customer_model.id,
            is_active=customer_model.is_active,
        )
