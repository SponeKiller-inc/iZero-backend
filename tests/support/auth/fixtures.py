import pytest

from app.application.constants.security import SecurityConstants
from app.application.security.auth_context import AuthContext
from app.application.security.authenticate import Authenticate
from app.application.security.hash_context import HashContext
from app.infrastructure.repositories.auth.role_permission import (
    AlchemyRolePermissionRepository,
)
from app.infrastructure.repositories.user.user import AlchemyUserRepository
from app.infrastructure.repositories.user.user_role import (
    AlchemyUserRoleRepository,
)
from app.infrastructure.services.jwt_access_token_generator import (
    JwtAccessTokenGenerator,
)
from app.infrastructure.services.time_provider import SystemTimeProvider


@pytest.fixture
def registered_user(anonymous_client) -> dict:
    """Registers a user through the API; returns the credentials."""
    credentials = {"email": "jan.novak@example.com", "password": "Heslo123"}
    anonymous_client.post(
        "/api/users/local",
        json=credentials,
    ).raise_for_status()
    return credentials


@pytest.fixture
def access_token(anonymous_client, registered_user) -> str:
    """Access token the registered user gets by signing in."""
    response = anonymous_client.post(
        "/api/auth/token/local",
        data={
            "username": registered_user["email"],
            "password": registered_user["password"],
        },
    )
    return response.raise_for_status().json()["access_token"]


@pytest.fixture
def signed_in_user_id(access_token) -> int:
    """ID of the signed-in user, read from their access token."""
    return JwtAccessTokenGenerator(
        SecurityConstants.ACCESS_TOKEN_SECRET_KEY
    ).decode(access_token).user_id


@pytest.fixture
def authorized(db, signed_in_user_id):
    """The use cases are called by the signed-in user."""
    user_id = signed_in_user_id
    AuthContext.set(user_id)
    Authenticate(
        AlchemyUserRepository(db),
        AlchemyUserRoleRepository(db),
        AlchemyRolePermissionRepository(db),
        SystemTimeProvider(),
    ).execute(user_id)
    yield
    AuthContext.clear()
    HashContext.clear()
