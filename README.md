# Bank · Django account simulator

A local banking exercise built around a custom Django user, an account balance and a transaction history. All amounts are simulated.

**Python · Django · SQLite**

## Why I built this

I wanted to understand what happens behind a transfer form. One submission changes two balances and creates a history entry. The useful question is whether all three records still agree when a request fails.

## How it works

| Source | Responsibility |
| --- | --- |
| [hello/urls.py](hello/urls.py) | Mounts the `digi` application at the site root. |
| [digi/models.py](digi/models.py) | Defines `CustomUser`, `UserAccount` and `Transaction`. |
| [digi/views.py](digi/views.py) | Processes deposits, withdrawals and transfers using account balances. |
| [templates/transaction.html](templates/transaction.html) | Displays the transaction history returned by the view. |

## Design decisions and trade-offs

The `digi` app separates identity, account balance and transaction history. Amount arithmetic uses `Decimal`. The transfer handler checks the sender’s balance, saves the debit, saves the credit and records the transfer. These writes happen in sequence. A failure between saves could leave inconsistent balances.

The history query filters by sender. This matters when checking the recipient’s side of a payment. The account balance and the outgoing transaction list answer different questions.

## Route guide

| Screen | Route | Purpose |
| --- | --- | --- |
| Deposit | `/deposite/` | Increase the active balance |
| Withdrawal | `/withdraw/` | Check funds before debiting |
| Transfer | `/sendmoney/` | Look up the recipient and update both accounts |
| History | `/transaction/` | Review outgoing activity by date |

## Local setup

### 1. Get the source

```sh
git clone https://github.com/itsroshan09/Bank-Django.git
cd Bank-Django
```

### 2. Isolate the Python environment

Use a fresh virtual environment with Python 3.10. In a disposable working copy, point the SQLite database in `hello/settings.py` at a new local file so the demo starts without existing records.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux run `python3.10 -m venv .venv` and `source .venv/bin/activate`. Set the SQLite `NAME` to `BASE_DIR / "demo.sqlite3"` in your local settings and keep that file out of version control.

### 3. Install and initialize

```sh
python -m pip install "Django==4.2.1"
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open [localhost:8000](http://127.0.0.1:8000/) and use synthetic records. The Django version follows the generated project settings.

### 4. Prepare test data

Use `/register/` to create two fictional identities. Sign in through `/login/` and use `/userinfo/` to record the account identifiers. The spelling `/deposite/` follows the current URL configuration.

## Walkthrough

Register two test users. Deposit 500 into one account and transfer 125 to the other. Compare the change in each balance, then attempt a withdrawal larger than the remaining balance. Check the sender’s history separately because the query filters by sender.

## What to verify

These are manual checks for a local build.

| Scenario | What to inspect |
| --- | --- |
| Deposit 500 into A | Record both starting balances first. A should increase by 500. |
| Send 125 from A to B | A should decrease by 125 and B should increase by 125. Their combined balance should stay constant during the transfer. |
| Withdraw more than available | The withdrawal branch should reject the amount without changing the balance. |

## What I would improve next

Wrap the debit, credit and history entry in `transaction.atomic()`. On a database with row locking I would lock both accounts in a stable order, reject nonpositive transfers and test concurrent submissions. A request identifier would help prevent duplicate transfers after retries.

## Scope

This is a classroom simulation. Do not use real payment information or rely on it for financial recordkeeping.
