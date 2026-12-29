from dataclasses import dataclass

from app.application.dto.customer.customer_person import (
    CustomerPersonIn,
)


@dataclass(frozen=True)
class UserCustomerPersonIn:
    """
    Input DTO for AddUserCustomerPerson and ChangeUserCustomerPerson
    use-cases.
    """
    user_id: int
    customer_person: CustomerPersonIn
