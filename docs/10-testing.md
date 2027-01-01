# 10 – Testing

## Tests

| Folder | What it checks |
|--------|----------------|
| `tests/unit` | The domain layer: the happy path of the entities, value objects and domain services, no edge cases |
| `tests/e2e` | Everything above the domain - use cases, repositories, authorization and the HTTP contract - through the endpoints: status codes and response bodies |

The E2E tests run against the PostgreSQL database
`izero_test` on the server of
`.env`. At the start of a run it is migrated to the head and seeded, as on a
deployment; every test runs in a transaction that is rolled back afterwards.

## Writing tests

Every layer of a new feature gets its tests. Rules for all of them:

- Every test file holds its own data - no shared test data. A
  test checks the values it defined itself.
- Only the domain layer has unit tests. Use cases and repositories have no
  unit tests of their own and nothing is replaced by fakes: they are tested
  through the endpoints by the E2E tests.
- The middleware is not replaced in E2E tests: a request stores its session and
  audit log and the user is authenticated by the stored roles and
  permissions. The `app_sessions` fixture only directs every database
  session of the application to the transaction of the test.
- Shared fixtures live in `tests/support/<area>/fixtures.py` (`database`,
  `seed`, `auth`, `api`), registered in
  `pytest_plugins` of `tests/support/conftest.py`. One fixture does one
  thing. E2E tests use `client` (signed in) or `anonymous_client`.
- There is no prepared user: before a test that needs one, the user is
  registered (`registered_user`) and signed in (`access_token`) through
  the API.
- A test prepares its data in its own body. A shared fixture is only for
  what most tests need (database, signed-in user, client).
  Test data never belongs there, it stays in the test file.

### A. E2E

`tests/e2e/<module>/test_<endpoint group>.py` - the HTTP contract through
real HTTP requests (`httpx`) to the application served by uvicorn, with the
real middleware chain, authorization, use cases and repositories.
Uvicorn runs in a thread of the test run, so the requests share the
transaction of the test. Port 8000 must be free. TLS is not tested: the
client only treats the address as https, so that it returns the `sid`
cookie.

- one happy-path test per endpoint: status code and the response body, no
  edge cases


### B. Unit

`tests/unit/<module>/` - the domain layer without a database:

| Test file | What it checks |
|-----------|----------------|
| `test_<entity>.py` | The happy path of the entity: creation and operations with valid data |
| `test_<value object or service>.py` | The happy path of a value object or domain service |
