from app.domain.users.entities.user_customer import UserCustomer
from app.infrastructure.models.user.user_customers import UserCustomerModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyUserCustomerRepository(BaseAlchemyRepository):
    def get(self, user_id: int, customer_id: int) -> UserCustomer | None:
        """
        Get assignment of the customer to the user

        Args:
            user_id: User ID
            customer_id: Customer ID

        Returns:
            UserCustomer entity if the customer is assigned to the user,
            else None
        """

        user_customer_model = (
            self.db
                .query(UserCustomerModel)
                .filter(
                    UserCustomerModel.user_id == user_id,
                    UserCustomerModel.customer_id == customer_id,
                )
                .first()
        )

        if user_customer_model is None:
            return None

        return self._to_entity(user_customer_model)

    def get_by_user_id(self, user_id: int) -> list[UserCustomer]:
        """
        Get customer assignments of the user

        Args:
            user_id: User ID

        Returns:
            UserCustomer entities, empty list if the user has no customers
        """

        user_customer_models = (
            self.db
                .query(UserCustomerModel)
                .filter(UserCustomerModel.user_id == user_id)
                .order_by(UserCustomerModel.id)
                .all()
        )

        return [
            self._to_entity(user_customer_model)
            for user_customer_model in user_customer_models
        ]

    def save(self, user_customer: UserCustomer) -> UserCustomer:
        """
        Save new customer assignment; a stored assignment cannot be changed,
        so an existing one is returned unchanged

        Args:
            user_customer: UserCustomer entity to save

        Returns:
            Saved user customer entity
        """

        if user_customer.id is None:
            return self._insert(user_customer)

        return user_customer

    def _insert(self, user_customer: UserCustomer) -> UserCustomer:
        user_customer_model = UserCustomerModel(
            user_id=user_customer.user_id,
            customer_id=user_customer.customer_id,
        )
        self.db.add(user_customer_model)
        self.db.flush()
        self.db.refresh(user_customer_model)

        return self._to_entity(user_customer_model)

    @staticmethod
    def _to_entity(user_customer_model: UserCustomerModel) -> UserCustomer:
        return UserCustomer(
            id=user_customer_model.id,
            user_id=user_customer_model.user_id,
            customer_id=user_customer_model.customer_id,
        )
