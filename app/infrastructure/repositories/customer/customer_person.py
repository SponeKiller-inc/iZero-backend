from app.domain.customers.entities.customer_person import CustomerPerson
from app.infrastructure.models.customer.customer_persons import (
    CustomerPersonModel,
)
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyCustomerPersonRepository(BaseAlchemyRepository):
    def get_by_customer_id(self, customer_id: int) -> CustomerPerson | None:
        """
        Get person assignment of the customer

        Args:
            customer_id: Customer ID

        Returns:
            CustomerPerson entity if found, else None
        """

        customer_person_model = (
            self.db
                .query(CustomerPersonModel)
                .filter(CustomerPersonModel.customer_id == customer_id)
                .first()
        )

        if customer_person_model is None:
            return None

        return self._to_entity(customer_person_model)

    def save(self, customer_person: CustomerPerson) -> CustomerPerson:
        """
        Save new person assignment; a stored assignment cannot be changed, so
        an existing one is returned unchanged

        Args:
            customer_person: CustomerPerson entity to save

        Returns:
            Saved customer person entity
        """

        if customer_person.id is None:
            return self._insert(customer_person)

        return customer_person

    def _insert(self, customer_person: CustomerPerson) -> CustomerPerson:
        customer_person_model = CustomerPersonModel(
            customer_id=customer_person.customer_id,
            person_id=customer_person.person_id,
        )
        self.db.add(customer_person_model)
        self.db.flush()
        self.db.refresh(customer_person_model)

        return self._to_entity(customer_person_model)

    @staticmethod
    def _to_entity(
        customer_person_model: CustomerPersonModel,
    ) -> CustomerPerson:
        return CustomerPerson(
            id=customer_person_model.id,
            customer_id=customer_person_model.customer_id,
            person_id=customer_person_model.person_id,
        )
