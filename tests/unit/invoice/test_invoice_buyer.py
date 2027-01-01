from app.domain.invoices.entities.invoice_buyer import InvoiceBuyer
from app.domain.invoices.value_objects.party_address import PartyAddress


def test_create_invoice_buyer():
    invoice_buyer = InvoiceBuyer.create(
        invoice_id=1,
        name="Petr Svoboda",
        registration_number=None,
        vat_number=None,
        address=PartyAddress(
            "Krátká 1",
            "Brno",
            "60200",
            "Česká republika",
        ),
    )

    assert invoice_buyer.invoice_id == 1
