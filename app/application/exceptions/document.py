from app.application.exceptions.base import ApplicationError


class DocumentPrintError(ApplicationError):
    """Document cannot be produced by the printing service."""
