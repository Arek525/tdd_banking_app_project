Bank App (TDD) 🚀
=================
Student project built with TDD. Core personal and business accounts, REST API in Flask, plus unit and integration tests with 100% coverage.

---

Key practices ✅
- **TDD:** every feature starts from a test (`unittest`, `parameterized`).
- **Mocking:** requests (tax ID check) and SMTP (history sending) are stubbed in tests.
- **CI:** GitHub Actions runs flake8, tests, and coverage at 100%.
- **Acceptance docs:** Gherkin scenarios in `app/features`.

---

Tech stack 🛠
- **Python 3.10, Flask**
- **Testing:** unittest, parameterized, unittest.mock, coverage
- **HTTP/config:** requests (external HTTP), environment variables

---

Domain features 💼
- **Personal accounts (`app/PersonalAccount.py`):** normalize names, validate PESEL (11 chars), optional promo code `PROM_***` (+50 PLN only if born after 1960), transaction history and opening balance.
- **Business accounts (`app/BusinessAccount.py`):** validate NIP (10 chars) via tax API (`BANK_APP_MF_URL`, default wl-test.mf.gov.pl); unregistered companies are rejected. Business loan requires balance > 2x amount and a history entry >= 1775 PLN.
- **Account operations (`app/Account.py`):** incoming/outgoing transfers, express transfers (fee 1 PLN personal, 5 PLN business), record history, send history via injected SMTPClient.
- **Personal loan (`PersonalAccount.kredyt_osobiste`):** grants funds when last 3 ops are deposits or when sum of last 5 exceeds requested amount.
- **Accounts registry (`app/AccountsRegistry.py`):** in-memory CRUD by PESEL, count accounts.
- **REST API (`app/API.py`):** endpoints to create/read/update/delete accounts, count accounts, and handle transfers (`incoming`, `outgoing`, `express`) using `AccountsRegistry`.
- **BDD (`app/features/account_registry.feature`):** CRUD scenarios as clear specification.

---

Tests and coverage 🧪
- **Unit tests:** `app/tests/` (personal/business accounts, loans, transfers, registry, history sending).
- **API tests:** `app/api_test/` (CRUD and transfers over HTTP on local Flask).
- **How to run tests:** `python -m unittest` or `python -m unittest discover app/tests`; for API tests start Flask first, then `python -m unittest discover app/api_test`.
- **Coverage:** `python -m coverage run -m unittest` and `python -m coverage report --fail-under=100`. HTML report in `htmlcov/`.

---

Local run 💻
```
python -m venv .venv
source .venv/bin/activate
pip install flask requests parameterized coverage
export FLASK_APP=app/API.py
flask run --port 5000
```
- Env var `BANK_APP_MF_URL` lets you override the tax API endpoint for NIP validation.
- Example account creation:
```
curl -X POST http://127.0.0.1:5000/api/accounts \
  -H "Content-Type: application/json" \
  -d '{"imie":"Jan","nazwisko":"Kowalski","pesel":"81060884337"}'
```

---

Structure (short) 🗂
- `app/Account.py` – base account, history, transfers, export history via email.
- `app/PersonalAccount.py` / `app/BusinessAccount.py` – personal and business logic.
- `app/AccountsRegistry.py` – in-memory registry for the API.
- `app/API.py` – REST API in Flask.
- `app/tests/` – unit tests (TDD).
- `app/api_test/` – REST integration tests.
- `app/features/` – BDD scenarios.

---

What you can learn here
- TDD discipline and setting acceptance criteria before implementation.
- Validating financial data (PESEL, NIP, promo codes) and handling edge cases.
- Keeping 100% coverage and working with coverage/CI.
- Mocking external services and dependency injection (SMTP, tax API).
