<div align="center">

# Earthquake Data App

**A Streamlit app where registered users explore, chart and manage recent earthquake records.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://earthquake-cst1510-dk.streamlit.app/)

</div>

---

## About

This app puts 500 earthquake records from the [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/) (magnitude 2.5 and above) into a SQLite database. After logging in, you can search, chart and edit the records without writing SQL.

## Features

- **Secure login**: registration and sign-in with bcrypt-hashed passwords
- **SQLite database**: create, read, update and delete records
- **Data page**: search by column and sort
- **Dashboard page**: metrics, filters and charts
- **Manage page**: add, edit and delete rows
- **External data**: fetched from the USGS API and saved as CSV

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data | pandas, requests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/Durwankkk/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python load_data.py                # load DATA/raw.csv into the database
streamlit run main.py
```

The data is already included as `DATA/raw.csv`. Run `python fetch_data.py` only if you want to download new records. Running `load_data.py` replaces the records table, so any edits made in the app are lost.

No API keys or secrets are needed.

## Usage

1. **Register** a new account (password of 8 or more characters) and **log in**.
2. Open **Data** to search and sort the records.
3. Open **Dashboard** to view metrics and charts.
4. Open **Manage** to add, edit or delete rows.

## Tests

```bash
pip install pytest
python -m pytest
```

8 tests cover registration, login, adding, updating and deleting records, and SQL injection. They use a temporary database, so app data is not touched.

## Project Structure

```text
CST1510_CW2/
├── main.py              # Entry point: register, log in, log out
├── pages/
│   ├── 1_Data.py        # Searchable, sortable table
│   ├── 2_Dashboard.py   # Metrics, filters and charts
│   └── 3_Manage.py      # Add, edit and delete rows
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Users table definition
│   ├── session.py       # Login state and page protection
│   ├── users.py         # Password hashing and user functions
│   └── records.py       # CRUD functions for records
├── tests/               # 8 pytest tests
├── DATA/                # raw.csv, app.db and products.csv
├── auth.py              # Earlier file-based login (not used by the app)
├── fetch_data.py        # Downloads and cleans the data
├── load_data.py         # Loads the CSV into SQLite
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; the app does not store plain-text passwords.
- Values in SQL queries are passed as **parameters**. Column names entered into queries are checked against the table's real columns.
- Data, Dashboard and Manage check `st.session_state` and stop if you are not logged in.

## Deployment

The app is deployed on **Streamlit Community Cloud** with `main.py` as the entry point. Its file storage is temporary, so accounts and edits made online can be lost when the app restarts.

## Author

**Durwank Kawdikar** · M01144637 · [GitHub](https://github.com/Durwankkk)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [U.S. Geological Survey (USGS)](https://earthquake.usgs.gov/)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Gemini for debugging deployment errors, report structure and diagrams; Claude for code and report review, debugging help, writing the automated tests, drafting this README and suggesting corrected report wording.
