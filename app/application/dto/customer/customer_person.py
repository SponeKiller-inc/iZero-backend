from dataclasses import dataclass

from app.application.dto.person.company import CompanyIn
from app.application.dto.person.entrepreneur import EntrepreneurIn
from app.application.dto.person.natural_person import NaturalPersonIn


@dataclass(frozen=True)
class CustomerPersonIn:
    """
    Input DTO for AddCustomerPerson and ChangeCustomerPerson use-cases; the
    type of the person details says which person type is requested.
    """
    customer_id: int
    person: NaturalPersonIn | EntrepreneurIn | CompanyIn
