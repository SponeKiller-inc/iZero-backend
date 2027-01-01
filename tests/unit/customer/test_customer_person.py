from app.domain.customers.entities.customer_person import CustomerPerson


def test_person_is_assigned_to_customer():
    assignment = CustomerPerson.assign(customer_id=3, person_id=7)

    assert assignment.id is None
    assert assignment.customer_id == 3
    assert assignment.person_id == 7
