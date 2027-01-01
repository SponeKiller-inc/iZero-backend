from app.domain.invoices.entities.invoice_payment_details import (
    InvoicePaymentDetails,
)


def test_create_invoice_payment_details():
    invoice_payment_details = InvoicePaymentDetails.create(
        invoice_id=1,
        bank_name="Česká spořitelna",
        account_prefix="000019",
        account_number="2000145399",
        bank_code="0800",
        iban="CZ6508000000192000145399",
    )

    assert invoice_payment_details.invoice_id == 1
