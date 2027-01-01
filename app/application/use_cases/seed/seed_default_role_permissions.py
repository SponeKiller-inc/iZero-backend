from app.application.constants.use_case import UseCase
from app.application.ports.time_provider import TimeProvider
from app.domain.auth.entities.role_permission import RolePermission
from app.domain.auth.repositories.role_permission import RolePermissionRepository
from app.domain.auth.value_object.permission_code import PermissionCode
from app.domain.shared.constants.entity_type import EntityType
from app.domain.shared.constants.role_type import REGULAR_ROLE_ID
from app.domain.shared.value_objects.entity import Entity

# Permissions the default "user" role needs to use the app out of the box
DEFAULT_USER_PERMISSIONS: tuple[tuple[EntityType, UseCase], ...] = (
    (EntityType.USERS, UseCase.USERS_ASSIGN_MODULE),
    (EntityType.USERS, UseCase.USERS_RETRIEVE_MODULE),
    (EntityType.USERS, UseCase.USERS_DELETE),
    (EntityType.USERS, UseCase.USERS_CHANGE_PASSWORD),
    (EntityType.BANK, UseCase.BANKS_RETRIEVE),
    (EntityType.BANK, UseCase.BANKS_RETRIEVE_ACCOUNT),
    (EntityType.BANK, UseCase.BANKS_ADD_ACCOUNT),
    (EntityType.BANK, UseCase.BANKS_CHANGE_ACCOUNT),
    (EntityType.BANK, UseCase.BANKS_ADD_USER_ACCOUNT),
    (EntityType.BANK, UseCase.BANKS_RETRIEVE_USER_ACCOUNT),
    (EntityType.BANK, UseCase.BANKS_CHANGE_USER_ACCOUNT),
    (EntityType.PERSONS, UseCase.PERSONS_ADD),
    (EntityType.PERSONS, UseCase.PERSONS_RETRIEVE),
    (EntityType.PERSONS, UseCase.PERSONS_CHANGE),
    (EntityType.PERSONS, UseCase.PERSONS_ASSIGN_ADDRESS),
    (EntityType.PERSONS, UseCase.PERSONS_RETRIEVE_ADDRESS),
    (EntityType.PERSONS, UseCase.PERSONS_RETRIEVE_LEGAL_FORMS),
    (EntityType.PERSONS, UseCase.PERSONS_RETRIEVE_TITLES),
    (EntityType.PERSONS, UseCase.PERSONS_ADD_USER_PERSON),
    (EntityType.PERSONS, UseCase.PERSONS_RETRIEVE_USER_PERSON),
    (EntityType.PERSONS, UseCase.PERSONS_CHANGE_USER_PERSON),
    (EntityType.CONTACTS, UseCase.CONTACTS_RETRIEVE_PHONE),
    (EntityType.CONTACTS, UseCase.CONTACTS_RETRIEVE_EMAIL),
    (EntityType.CONTACTS, UseCase.CONTACTS_RETRIEVE_PHONE_PREFIXES),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CREATE),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_DISABLE),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_BANK_ACCOUNT),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_BANK_ACCOUNT),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_BANK_ACCOUNT),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CREATE_USER_CUSTOMER),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMERS),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_DELETE_USER_CUSTOMER),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_USER_CUSTOMER_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMER_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_USER_CUSTOMER_PERSON),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_ADD_USER_CUSTOMER_BANK_ACCOUNT),
    (
        EntityType.CUSTOMERS,
        UseCase.CUSTOMERS_RETRIEVE_USER_CUSTOMER_BANK_ACCOUNT,
    ),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_CHANGE_USER_CUSTOMER_BANK_ACCOUNT),
    (EntityType.CUSTOMERS, UseCase.CUSTOMERS_VERIFY_USER_CUSTOMER),
    (EntityType.INVOICES, UseCase.INVOICES_CREATE),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_DOCUMENT),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_USER_INVOICES),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_CUSTOMER_INVOICES),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_VAT_RATES),
    (EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_CURRENCIES),
    (EntityType.INVOICES, UseCase.INVOICES_BUILD_PARTY),
)


class SeedDefaultRolePermissions:
    """Grants the default (regular/user) role its baseline permissions."""

    def __init__(
        self,
        role_permission_repository: RolePermissionRepository,
        time_provider: TimeProvider,
    ) -> None:
        self.role_permission_repository = role_permission_repository
        self.time_provider = time_provider

    def execute(self) -> None:
        now = self.time_provider.now()
        existing_codes = {
            (role_permission.permission_code.entity.type, role_permission.permission_code.method)
            for role_permission in self.role_permission_repository.get(REGULAR_ROLE_ID, now)
        }

        for entity_type, use_case in DEFAULT_USER_PERMISSIONS:
            if (entity_type, use_case.value) in existing_codes:
                continue

            permission = RolePermission.create_permission(
                role_id=REGULAR_ROLE_ID,
                permission_code=PermissionCode(entity=Entity(entity_type), method=use_case.value),
                current_time=now,
            )
            self.role_permission_repository.save(permission)
