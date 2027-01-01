from app.domain.users.entities.user_customer import UserCustomer


def test_customer_is_assigned_to_user():
    user_customer = UserCustomer.assign(user_id=3, customer_id=7)

    assert user_customer.id is None
    assert user_customer.user_id == 3
    assert user_customer.customer_id == 7
