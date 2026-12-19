# Personal Expense Tracker

A small Streamlit app for recording expenses. It is the demo project for the tutorial "Deploy Your First Python Application Online for Free".

**Live app:** add your URL here after you deploy, for example `https://yourname-expense-tracker.streamlit.app`

## What the app does

- Enter a description, a category, an amount and a date.
- Show all expenses in a table.
- Calculate the total spent.
- Draw a bar chart of spending by category.
- Download the expenses as a CSV file.

Expenses are kept in the browser session only. If you refresh the page, the list is empty again. There is no database and no login.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | The Streamlit application |
| `requirements.txt` | Python packages the app needs |
| `README.md` | This description |
| `.gitignore` | Files Git must never upload |

## Run it on your computer

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. Run the command from the folder that contains `app.py`.

## Quick test

1. Click **Add expense** with an empty description. The app shows a warning.
2. Add Lunch (Food, 12.50), Bus ticket (Transport, 3.00) and Pizza (Food, 7.50).
3. The table has three rows, **Total spent** shows 23.00, and the chart shows Food at 20.00 and Transport at 3.00.
4. **Download as CSV** saves the three rows. **Clear all expenses** empties the list.

## Deploy on Streamlit Community Cloud

1. Put the four files at the root of a public GitHub repository.
2. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
3. Click **Create app**, then **Yup, I have an app**.
4. Choose your repository, the branch `main` and the file `app.py`.
5. Click **Deploy**.

The free hosting rules can change. See the [Community Cloud documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud).

## Security

Never commit passwords, API keys or tokens. This app needs none. If you add one later, keep it in `.streamlit/secrets.toml` (already listed in `.gitignore`) and paste its content in the **Secrets** box under Advanced settings when you deploy.
