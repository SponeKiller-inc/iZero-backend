# 10 – Testing

## Tests

| Folder | What it checks |
|--------|----------------|
| `tests/unit/domain` | Validation rules and invariants of the entities and value objects |
| `tests/unit/application` | The use cases with the real repositories and use cases of other modules against the test database: results, stored data and errors |
| `tests/e2e` | The HTTP contract: status codes, response bodies, `message_id` values |

The tests run against the PostgreSQL database `izero_test` on the server of
`.env`. At the start of a run it is migrated to the head and seeded, as on a
deployment; every test runs in a transaction that is rolled back afterwards.

## Writing tests

Every layer of a new feature gets its tests. Rules for all of them:

- Every test file holds its own data - no shared test data module. A
  test checks the values it defined itself.
- Repositories and use cases are never replaced by fakes, not even those
  of other modules.
- The middleware is not replaced either: a request stores its session and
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
- Test data is created the way the application creates it - through the
  API or a use case, not by writing to the repository or the table.
  Exception: states no use case can produce (an expired session, a user
  without a role).
- A test prepares its data in its own body. A shared fixture is only for
  what most tests need (database, signed-in user, client).
- Run everything with `pytest`, one folder with `pytest tests/e2e`.

### A. E2E

`tests/e2e/<module>/test_<endpoint group>.py` - the HTTP contract through
real HTTP requests (`httpx`) to the application served by uvicorn, with the
real middleware chain, authorization, use cases and repositories (copy
`tests/e2e/customer/`). Uvicorn runs in a thread of the test run, so the
requests share the transaction of the test. Port 8000 must be free. TLS is not tested:
the client only treats the address as https, so that it returns the `sid`
cookie.

- success: status code and the response body
- every application error of the endpoint: status code and `message_id`,
  and that nothing was stored
- a request without signing in is rejected

The middleware has its own tests in `tests/e2e/middleware/`
(`test_authenticate.py`, `test_sid.py`, `test_http_audit.py`).

### B. Unit

One folder per layer, the tests of one module in its own subfolder
(`tests/unit/<layer>/<module>/`). The repositories have no tests of their
own; the use case tests and the E2E tests run them against the test database:

| Folder | Test file | What it checks |
|--------|-----------|----------------|
| `tests/unit/domain/<module>` | `test_<entity>.py` | Validation and invariants of the entity |
| `tests/unit/application/<module>` | `test_<use case group>.py` | Results, stored data and errors of the use cases |

## Running tests

```powershell
pip install -r requirements-dev.txt
createdb -U postgres izero_test   # once, the database must exist
pytest
pytest --cov=app --cov-report=term-missing
```

## Required coverage

- [ ] Password verification and hashing
- [ ] JWT encode/decode including expiry and malformed tokens
- [ ] Google id_token verification (mocked)
- [ ] Session initialization and restoration
- [ ] Authorization by role and time validity
- [ ] The `valid_at` filter over tables with validity
- [ ] Error responses and `message_id` values

## Definition of Done

TODO: define (e.g. every new use case has unit tests, every new endpoint has an API test, migrations verified for both upgrade and downgrade).
