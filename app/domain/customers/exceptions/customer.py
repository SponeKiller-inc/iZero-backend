from app.domain.shared.exceptions.errors import DomainError


class CustomerValidationError(DomainError):
    """Reserved for customer validation errors"""

class CustomerInactiveError(CustomerValidationError):
    """Customer has already been disabled"""
