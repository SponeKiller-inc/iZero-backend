from enum import Enum
from typing import Self


class UseCase(str, Enum):
    USERS_ASSIGN_MODULE = "assign_module"
    USERS_RETRIEVE_MODULE = "retrieve_module"
    USERS_DELETE = "delete_user"
    USERS_CHANGE_PASSWORD = "change_password"
    AUTH_ASSIGN_ROLE_PERMISSION = "assign_role_permission"
    MODULES_CREATE = "create_module"
    MODULES_CREATE_GROUP = "create_module_group"
    BANKS_RETRIEVE = "retrieve_banks"
    BANKS_RETRIEVE_ACCOUNT = "retrieve_bank_account"
    BANKS_ADD_ACCOUNT = "add_bank_account"
    BANKS_CHANGE_ACCOUNT = "change_bank_account"
    BANKS_ADD_USER_ACCOUNT = "add_user_bank_account"
    BANKS_RETRIEVE_USER_ACCOUNT = "retrieve_user_bank_account"
    BANKS_CHANGE_USER_ACCOUNT = "change_user_bank_account"
    PERSONS_ADD = "add_person"
    PERSONS_RETRIEVE = "retrieve_person"
    PERSONS_CHANGE = "change_person"
    PERSONS_ASSIGN_ADDRESS = "assign_person_address"
    PERSONS_RETRIEVE_ADDRESS = "retrieve_person_address"
    PERSONS_RETRIEVE_LEGAL_FORMS = "retrieve_legal_forms"
    PERSONS_RETRIEVE_TITLES = "retrieve_titles"
    PERSONS_ADD_USER_PERSON = "add_user_person"
    PERSONS_RETRIEVE_USER_PERSON = "retrieve_user_person"
    PERSONS_CHANGE_USER_PERSON = "change_user_person"
    CONTACTS_RETRIEVE_PHONE = "retrieve_phone"
    CONTACTS_RETRIEVE_EMAIL = "retrieve_email"
    CONTACTS_RETRIEVE_PHONE_PREFIXES = "retrieve_phone_prefixes"
    CUSTOMERS_CREATE = "create_customer"
    CUSTOMERS_RETRIEVE = "retrieve_customer"
    CUSTOMERS_DISABLE = "disable_customer"
    CUSTOMERS_ADD_PERSON = "add_customer_person"
    CUSTOMERS_RETRIEVE_PERSON = "retrieve_customer_person"
    CUSTOMERS_CHANGE_PERSON = "change_customer_person"
    CUSTOMERS_ADD_BANK_ACCOUNT = "add_customer_bank_account"
    CUSTOMERS_RETRIEVE_BANK_ACCOUNT = "retrieve_customer_bank_account"
    CUSTOMERS_CHANGE_BANK_ACCOUNT = "change_customer_bank_account"
    CUSTOMERS_CREATE_USER_CUSTOMER = "create_user_customer"
    CUSTOMERS_RETRIEVE_USER_CUSTOMERS = "retrieve_user_customers"
    CUSTOMERS_DELETE_USER_CUSTOMER = "delete_user_customer"
    CUSTOMERS_ADD_USER_CUSTOMER_PERSON = "add_user_customer_person"
    CUSTOMERS_RETRIEVE_USER_CUSTOMER_PERSON = "retrieve_user_customer_person"
    CUSTOMERS_CHANGE_USER_CUSTOMER_PERSON = "change_user_customer_person"
    CUSTOMERS_ADD_USER_CUSTOMER_BANK_ACCOUNT = "add_user_customer_bank_account"
    CUSTOMERS_RETRIEVE_USER_CUSTOMER_BANK_ACCOUNT = (
        "retrieve_user_customer_bank_account"
    )
    CUSTOMERS_VERIFY_USER_CUSTOMER = "verify_user_customer"
    CUSTOMERS_CHANGE_USER_CUSTOMER_BANK_ACCOUNT = (
        "change_user_customer_bank_account"
    )
    INVOICES_CREATE = "create_invoice"
    INVOICES_RETRIEVE = "retrieve_invoice"
    INVOICES_RETRIEVE_DOCUMENT = "retrieve_invoice_document"
    INVOICES_RETRIEVE_USER_INVOICES = "retrieve_user_invoices"
    INVOICES_RETRIEVE_CUSTOMER_INVOICES = "retrieve_customer_invoices"
    INVOICES_RETRIEVE_VAT_RATES = "retrieve_vat_rates"
    INVOICES_RETRIEVE_CURRENCIES = "retrieve_currencies"
    INVOICES_BUILD_PARTY = "build_invoice_party"

    @classmethod
    def has_member(cls, name: str) -> bool:
        return name in cls.__members__

    @classmethod
    def get_member(cls, name: str) -> Self | None:
        return cls.__members__.get(name)