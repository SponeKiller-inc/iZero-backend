from app.application.exceptions.base import ApplicationError


class InvoiceNotFoundError(ApplicationError):
    """User has no invoice of the number."""

class InvoiceValidationError(ApplicationError):
    """Invoice details violate the invoice rules given by business."""

class InvoiceSupplierIncompleteError(ApplicationError):
    """User is missing personal and bank details"""

class InvoiceDocumentError(ApplicationError):
    """Invoice document cannot be produced by the printing service."""

class VatRateNotFoundError(ApplicationError):
    """VAT rate is not in the catalogue."""

class CurrencyNotFoundError(ApplicationError):
    """Currency is not in the catalogue."""
