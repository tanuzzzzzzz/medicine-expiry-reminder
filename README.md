# Medicine Expiry Reminder

A Python app for tracking medicine quantities and expiry dates. Open the dashboard to see which entries have expired and which are due in the next seven days.

**Python · Streamlit · SQLite**

[Source code](app.py) · [Automated tests](test_app.py) · [Run locally](#run-locally)

![Dashboard showing eight fictional records, one expired and two expiring soon](dashboard.png)

## What you can do

- Add a medicine with its name, quantity and expiry date.
- Search by part of a name, ignoring capitalization.
- Edit a record or delete it when it leaves your inventory.

The dashboard counts **records**, so one entry with a quantity of 12 counts once. Searching filters the list while the dashboard continues to show the full inventory.

## Run locally

With Git and Python 3.11 installed, run these commands in a macOS or Linux terminal.

```bash
git clone https://github.com/tanuzzzzzzz/medicine-expiry-reminder.git
cd medicine-expiry-reminder
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows, use `py -3.11 -m venv .venv` and activate with `.\.venv\Scripts\Activate.ps1` in PowerShell.

## Try the dashboard

Start with an empty inventory and add these sample records.

| Name | Expiry date | Expected label |
| --- | --- | --- |
| Sample A | Yesterday | Expired |
| Sample B | Today | Expiring Soon |
| Sample C | 7 days from today | Expiring Soon |
| Sample D | 8 days from today | Safe |

The dashboard should show **4 total**, **1 expired**, **2 expiring soon** and **1 safe**. Search for `sample c` and move its expiry date to yesterday. The expired count should rise to 2.

## Run the tests

Run `python -m unittest -v` after installing the dependencies. The [three Streamlit tests](test_app.py) use a temporary SQLite database. They check expiry boundaries, blank names, case-insensitive search, editing and deletion without touching your inventory.

## How it works

[app.py](app.py) creates a SQLite database named `medicines.db` on first run. It uses parameterized SQL for inserts, updates and deletes. Each time the app runs, it compares the stored dates with the current date on the machine running Streamlit.

Reminders appear in the dashboard only. The “Safe” label means the recorded expiry date is more than seven days away. It does not assess whether a medicine is safe to use.

The app uses one database per installation with no separate user accounts. Use fictional entries on shared deployments. The local database is excluded from Git.
