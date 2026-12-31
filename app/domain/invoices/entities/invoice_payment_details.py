from typing import Self


class InvoicePaymentDetails:
    """
    Represents the banking details of the supplier the invoice is paid to;
    a snapshot of the supplier's bank account at the time the invoice is
    created.

    Attributes:
        id: The invoice payment details ID.
        invoice_id: The ID of the invoice the payment details belong to.
        bank_name: The name of the bank.
        account_prefix: The domestic account prefix (zeros if none).
        account_number: The domestic account number.
        bank_code: The national bank code.
        iban: The IBAN of the account.
    """

    def __init__(
        self,
        id: int | None,
        invoice_id: int,
        bank_name: str,
        account_prefix: str,
        account_number: str,
        bank_code: str,
        iban: str,
    ):
        self.id = id
        self.invoice_id = invoice_id
        self.bank_name = bank_name
        self.account_prefix = account_prefix
        self.account_number = account_number
        self.bank_code = bank_code
        self.iban = iban

    @classmethod
    def create(
        cls,
        invoice_id: int,
        bank_name: str,
        account_prefix: str,
        account_number: str,
        bank_code: str,
        iban: str,
    ) -> Self:
        """
        Creates the payment details of an invoice.

        Args:
            invoice_id: The ID of the invoice the payment details belong to.
            bank_name: The name of the bank.
            account_prefix: The domestic account prefix (zeros if none).
            account_number: The domestic account number.
            bank_code: The national bank code.
            iban: The IBAN of the account.

        Returns:
            The newly created invoice payment details.
        """
        return cls(
            id=None,
            invoice_id=invoice_id,
            bank_name=bank_name,
            account_prefix=account_prefix,
            account_number=account_number,
            bank_code=bank_code,
            iban=iban,
        )
