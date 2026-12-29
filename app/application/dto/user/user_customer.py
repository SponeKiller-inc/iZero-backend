from dataclasses import dataclass


@dataclass(frozen=True)
class UserCustomerIn:
    """
    Input DTO identifying a customer of the user.
    """
    user_id: int
    customer_id: int
