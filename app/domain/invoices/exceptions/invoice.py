from app.domain.shared.exceptions.errors import DomainError


class InvoiceValidationError(DomainError):
    """Invoice details violate the invoice rules"""


class InvoiceNumberTakenError(DomainError):
    """The supplier already has an invoice of the number"""
