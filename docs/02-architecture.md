# 02 – Architecture

The project follows a layered (clean) architecture. Dependencies always point inward — the domain knows nothing about the application layer, and the application layer knows nothing about infrastructure.

## Layers

```mermaid
flowchart TD
    I[infrastructure<br/>API, ORM models, repositories, services] --> A[application<br/>use cases, DTOs, ports, security]
    A --> D[domain<br/>entities, value objects, repository interfaces]
```

| Layer | Directory | Responsibility | What does not belong here |
|-------|-----------|----------------|---------------------------|
| Domain | `app/domain` | Entities, value objects, domain exceptions, repository interfaces | SQLAlchemy, FastAPI, HTTP |
| Application | `app/application` | Use cases, DTOs, ports (protocols), authentication/authorization | Concrete technologies |
| Infrastructure | `app/infrastructure` | FastAPI endpoints, middleware, SQLAlchemy models and repositories, external services | Business rules |

## Package structure

```
app/
├── domain/            # addresses, auth, bank, customers, modules, persons, session, shared, users
│   └── <context>/
│       ├── entities/          # domain entities
│       ├── value_objects/     # immutable value types
│       ├── repositories/      # abstract repository interfaces
│       └── exceptions/        # domain exceptions
├── application/
│   ├── use_cases/     # auth, sessions, users
│   ├── dto/           # input/output contracts of use cases
│   ├── ports/         # TimeProvider, PasswordHasher, TokenGenerator, IdentityProvider, ...
│   ├── security/      # AuthContext, Authenticate, Authorize, hash context
│   ├── constants/
│   └── exceptions/
└── infrastructure/
    ├── api/           # main.py, router.py, endpoints/, middleware/, schemas/, dependency/, errors/
    ├── models/        # SQLAlchemy ORM models
    ├── repositories/  # repository implementations (Alchemy*)
    ├── services/      # JWT, hashing, token generators, time
    ├── providers/     # Google identity provider
    ├── database/      # Base, engine, session
    ├── alembic/       # migrations
    └── config.py      # Settings
```

## Naming conventions

- A use case is a class with a single `execute()` method, named after a verb (`InitializeSession`, `Authenticate`).
- DTOs are named `<UseCase>In` / `<UseCase>Out`.
- ORM models are named `<Entity>Model` (e.g. `UserRoleModel`).
- Repository implementations are named `Alchemy<Entity>Repository` and inherit from `BaseAlchemyRepository`.
- A domain entity never shares its name with an ORM model — mapping happens inside the repository.
- Repository methods follow a fixed contract: `get` always looks up by the entity's key (id or, for owned/child entities, the parent id that identifies it, e.g. `session_id`), `delete` always takes that same id, and `save` always takes the domain entity/model itself (handles both insert and update).
- Any lookup that is not by that key gets a `_by_<field>` suffix (e.g. `get_by_external_id`, `get_last_user_session`), so a bare `get`/`delete` always means "by key".
- Entities never get their mutable fields set directly from outside — changes go through a method (`create`/`create_*` for construction, `update` for mutating an existing instance) that enforces the entity's invariants. Validation never sits in the body of these methods, it lives in two private static methods:
  - `_validate` – pre-validation of the input, called first, before the domain operation; shared by `create` and `update` when they have the same rules (e.g. `Address.create` / `Address.update`).
  - `_validate_post` – validation of the values produced by the domain operation (e.g. calculated totals), called after the operation and before the entity is built or changed (e.g. `Invoice.create`).

## HTTP request flow

```mermaid
sequenceDiagram
    participant C as Client
    participant AM as AuthMiddleware
    participant SM as SIDMiddleware
    participant AU as AuthenticateMiddleware
    participant E as Endpoint
    participant UC as Use case (@authorize)
    participant R as Repository
    participant DB as PostgreSQL

    C->>AM: HTTP request
    AM->>AM: extract and decode JWT -> request.state.user_id
    AM->>SM: next
    SM->>SM: InitializeSession (sid cookie)
    SM->>AU: next
    AU->>AU: precompute permission hashes for user's roles -> HashContext
    AU->>E: next
    E->>UC: DTO
    UC->>UC: @authorize validates access
    UC->>R: domain entity
    R->>DB: SQL
    DB-->>C: ResponseContainer (JSON)
```

> Note: Starlette runs middleware in reverse registration order, which is why `AuthMiddleware` is added last.

> Note: `AuthenticateMiddleware` only confirms the user is authenticated and precomputes which (entity, method) pairs they may call. The actual access check per use case happens inside the use case itself, via `@authorize` — see [06 – Security § Authorization](06-security.md#authorization) for details.

## Dependency injection

Dependencies are composed in `app/infrastructure/api/dependency/` using `Depends`. The container builds repositories and services and passes them to the use case.

TODO: decide whether to introduce a single DI container instead of inheriting from use case classes.

## Known technical debt

TODO: keep this list up to date (e.g. inconsistent imports in `endpoints/token.py`, DB sessions opened directly inside middleware, missing transaction boundaries).
