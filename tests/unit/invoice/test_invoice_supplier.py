from app.domain.invoices.entities.invoice_supplier import InvoiceSupplier
from app.domain.invoices.value_objects.party_address import PartyAddress


def test_create_invoice_supplier():
    invoice_supplier = InvoiceSupplier.create(
        invoice_id=1,
        name="Jan Novák",
        registration_number=None,
        vat_number=None,
        address=PartyAddress(
            "Dlouhá 12",
            "Praha",
            "11000",
            "Česká republika",
        ),
    )

    assert invoice_supplier.invoice_id == 1
