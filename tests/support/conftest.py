import os

os.environ.update({
    "DATABASE_NAME": "izero_test",
    "PWD_CONTEXT_SCHEME": "pbkdf2_sha256",
    "USER_MODULE_EXPIRE_MINUTES": "1440",
    "CORS_ALLOW_ORIGINS": "[]",
    "CORS_ALLOW_METHODS": "[]",
    "CORS_ALLOW_HEADERS": "[]",
    "SENTRY_DSN": "",
    "GOOGLE_OAUTH_CLIENT_ID": "test",
    "RUIAN_QUERY_URL": (
        "https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/"
        "Prohlizeci_sluzba_nad_daty_RUIAN/MapServer/1/query"
    ),
    "RUIAN_PAGE_SIZE": "2000",
    "RUIAN_REQUEST_TIMEOUT_SECONDS": "30",
    "PRINT_MODULE_URL": "http://print.invalid",
    "AUTH_SECRET": "test",
    "ACCESS_TOKEN_SECRET_KEY": "test",
    "ADMIN_PASSWORD": "test",
})

pytest_plugins = [
    "tests.support.database.fixtures",
    "tests.support.seed.fixtures",
    "tests.support.auth.fixtures",
    "tests.support.api.fixtures",
    "tests.support.contact.fixtures",
    "tests.support.person.fixtures",
    "tests.support.customer.fixtures",
]
