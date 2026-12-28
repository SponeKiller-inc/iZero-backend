import pytest

from app.application.seed_data.banks import BANKS
from app.infrastructure.providers.ruian_address import RUIANAddressProvider
from app.infrastructure.seed import run as seed


@pytest.fixture(scope="session")
def bank_seat_addresses():
    """
    The seed downloads from RÚIAN only the seats of the seeded banks.
    """
    codes = ", ".join(str(code) for code in sorted({b[-1] for b in BANKS}))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(
            RUIANAddressProvider,
            "_BASE_WHERE",
            f"{RUIANAddressProvider._BASE_WHERE} AND kod IN ({codes})",
        )
        yield


@pytest.fixture(scope="session")
def database(migrated_database, bank_seat_addresses):
    """Test database seeded as on a deployment."""
    seed.run()
