from typing import Any, Protocol


class DocumentPrinter(Protocol):
    def print(self, template: str, data: dict[str, Any]) -> bytes:
        """
        Print a document of the template as a PDF document

        Args:
            template: Template of the document, e.g. `invoices/classic`
            data: Data filled in the template

        Returns:
            Content of the PDF document

        Raises:
            DocumentPrintError: If the document cannot be produced
        """
        ...
