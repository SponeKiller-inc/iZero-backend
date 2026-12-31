from typing import Any

import requests

from app.application.exceptions.document import DocumentPrintError


class PrintModuleDocumentPrinter:
    """
    Prints documents by the iZero Print Module service, exposing the
    `DocumentPrinter` port.
    """

    def __init__(self, base_url: str, request_timeout_seconds: int):
        """
        Initialize provider.

        Args:
            base_url: URL of the Print Module, without the `/api` prefix.
            request_timeout_seconds: Timeout for printing one document.
        """
        self.base_url = base_url
        self.request_timeout_seconds = request_timeout_seconds

    def print(self, template: str, data: dict[str, Any]) -> bytes:
        """
        Print a document of the template as a PDF document

        Args:
            template: Template of the document
            data: Data filled in the template

        Returns:
            Content of the PDF document

        Raises:
            DocumentPrintError: If the Print Module cannot be reached or
                refuses to print the document
        """
        try:
            response = requests.post(
                f"{self.base_url.rstrip('/')}/api/{template}",
                json=data,
                timeout=self.request_timeout_seconds,
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise DocumentPrintError("Failed to print the document") from e

        return response.content
