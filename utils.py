from datetime import datetime, timezone
import json
import os
import pandas as pd

DATA_FILE = "data/habits.json"


def load_data():
  """Loads habit tracking history from local JSON, or initializes it."""
  if not os.path.exists("data"):
    os.makedirs("data")

  if not os.path.exists(DATA_FILE):
    initial_data = {
        "last_reset": str(datetime.now(timezone.utc).date()),
        "logs": {},
    }
    save_data(initial_data)
    return initial_data

  with open(DATA_FILE, "r") as f:
    try:
      return json.load(f)
    except json.JSONDecodeError:
      return {"last_reset": str(datetime.now(timezone.utc).date()), "logs": {}}


def save_data(data):
  """Saves data back to the JSON file."""
  with open(DATA_FILE, "w") as f:
    json.dump(data, f, indent=4)


def check_midnight_reset(data):
  """Checks if the calendar day has changed and handles reset logic."""
  today_str = str(datetime.now(timezone.utc).date())
  if data.get("last_reset") != today_str:
    data["last_reset"] = today_str
    save_data(data)
  return today_str


def get_analytics_dataframe(data):
  """Converts raw JSON logs into a Pandas DataFrame for plotting and streaks."""
  logs = data.get("logs", {})
  if not logs:
    return pd.DataFrame(columns=["Date", "CompletionRate", "CompletedCount"])

  records = []
  TOTAL_HABITS = 36

  for date_str, habits_dict in logs.items():
    completed = sum(1 for v in habits_dict.values() if v is True)
    rate = (completed / TOTAL_HABITS) * 100
    records.append({
        "Date": pd.to_datetime(date_str),
        "CompletionRate": round(rate, 1),
        "CompletedCount": completed,
    })

  df = pd.DataFrame(records)
  df = df.sort_values("Date").reset_index(drop=True)
  return df
