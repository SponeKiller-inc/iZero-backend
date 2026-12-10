from app.application.exceptions.base import ApplicationError


class CustomerNotFoundError(ApplicationError):
    pass

class CustomerInactiveError(ApplicationError):
    """Customer has been disabled; it cannot be used or changed."""

class CustomerPersonNotFoundError(ApplicationError):
    """Customer has no person."""

class CustomerPersonAlreadyExistsError(ApplicationError):
    """Customer already has a person."""

class CustomerBankAccountNotFoundError(ApplicationError):
    """Customer has no bank account."""

class CustomerBankAccountAlreadyExistsError(ApplicationError):
    """Customer already has a bank account."""
