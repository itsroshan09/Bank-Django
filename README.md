# Bank · Django account simulator

A local banking exercise built around a custom Django user, an account balance and a transaction history. All amounts are simulated.

## How it works

| Source | Responsibility |
| --- | --- |
| [hello/urls.py](hello/urls.py) | Mounts the `digi` application at the site root. |
| [digi/models.py](digi/models.py) | Defines `CustomUser`, `UserAccount` and `Transaction`. |
| [digi/views.py](digi/views.py) | Processes deposits, withdrawals and transfers using account balances. |
| [templates/transaction.html](templates/transaction.html) | Displays the transaction history returned by the view. |

## Local setup

Use a fresh virtual environment with Python 3.10. In a disposable working copy, point the SQLite database in `hello/settings.py` at a new local file so the demo starts without existing records.

```sh
python -m pip install "Django==4.2.1"
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open [localhost:8000](http://127.0.0.1:8000/) and use synthetic records. The Django version follows the generated project settings.

## Walkthrough

Register two test users. Deposit 500 into one account and transfer 125 to the other. Compare the change in each balance, then attempt a withdrawal larger than the remaining balance. Check the sender’s history separately because the query filters by sender.

## Scope

This is a classroom simulation. Do not use real payment information or rely on it for financial recordkeeping.
