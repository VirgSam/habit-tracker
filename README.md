# 🧘 Minimalist Habit & Routine Tracker

A cross-platform, distraction-free personal operating system built with **Python** and **Streamlit**. Designed to bridge mental clarity and physical discipline, this tracker unifies daily mindset rituals, randomized martial arts conditioning, strength training, and guided yoga poses into a single mobile-friendly dashboard.

---

## ✨ Key Features

* **🧠 Mind & Spirit Core:** Daily checkboxes for Vipassana meditation, Stoic reflection, gratitude, intention setting, mental contrasting, and evening reviews.
* **💪 Body & Movement Track:**
  * Structured 4-stage joint and mobility warmups.
  * Strength benchmarks (pull-ups, rocking push-ups, multi-level sit-ups, and full-body conditioning) with built-in video form references.
  * **🎲 Jujutsu Drill Randomizer:** One-click daily drill generator (`shrimp + flat rolls`, `Jacare crawls + S-sits`, `sit-throughs + rolls`) powered by Streamlit session state to keep solo movement fresh.
* **🧘 Guided 20-Pose Yoga Flow:** Individual pose tracking paired with collapsible alignment cues (`💡` popovers) so your screen stays clean while form notes stay one tap away.
* **📊 Real-Time Progress & Analytics:**
  * Live daily completion progress bar.
  * Automatic UTC midnight reset logic (`utils.py`) that archives completed days into `data/habits.json`.
  * Interactive **Weekly (7-day)** and **Monthly (30-day)** completion trend charts powered by **Pandas**.

---

## 🏗️ Project Architecture

```text
habit_tracker/
├── app.py               # Main Streamlit UI, randomizer logic, and analytics views
├── utils.py             # JSON persistence, UTC midnight reset engine, and Pandas data processing
├── requirements.txt     # Python dependencies for local and Streamlit Cloud deployment
├── data/
│   └── habits.json      # Auto-generated daily habit log archive
└── README.md            # Project documentation
```

---

## 🚀 Prerequisites & Installation

Before running the application, ensure you have **Python 3.10+** and **`uv`** (an ultra-fast Python package and environment manager) installed on your system.

### Step 1: Install `uv` (if not already installed)

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
*(Alternatively, you can install `uv` via pip: `pip install uv`)*

### Step 2: Clone the Repository
```bash
git clone https://github.com/VirgSam/habit-tracker.git
cd habit-tracker
```

### Step 3: Create Virtual Environment & Install Dependencies

**Windows (PowerShell):**
```powershell
# 1. Create the virtual environment
uv venv

# 2. Allow local script execution (if blocked by Windows policy)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

# 3. Activate the virtual environment
.venv\Scripts\Activate.ps1

# 4. Install required packages
uv pip install -r requirements.txt
```

**macOS / Linux:**
```bash
# 1. Create and activate the virtual environment
uv venv
source .venv/bin/activate

# 2. Install required packages
uv pip install -r requirements.txt
```

*(Note: If you do not have a `requirements.txt` file yet, you can install the core packages directly via `uv pip install streamlit pandas plotly`.)*

---

## ▶️ Running the Application

With your virtual environment activated, start the Streamlit development server:

```bash
streamlit run app.py
```

Your default web browser will automatically open the application at `http://localhost:8501`.

---

## 📱 Mobile Access (Streamlit Cloud)

1. Push your repository to GitHub.
2. Deploy the repository via [Streamlit Community Cloud](https://share.streamlit.io/) pointing to `app.py`.
3. Open your live `.streamlit.app` URL on your phone.
4. Tap **Share → Add to Home Screen** (iOS) or **Menu → Add to Home screen** (Android) to use it like a native mobile app.

> **⚠️ Cloud Storage Note:** Streamlit Cloud uses an ephemeral filesystem. When hosted on the free tier, `data/habits.json` resets if the container reboots or sleeps after inactivity. For permanent cross-device history, connect `utils.py` to Google Sheets or a cloud database.

---

## 🛠️ Tech Stack
* **Frontend & State Management:** Streamlit
* **Data Processing & Analytics:** Pandas & Plotly
* **Storage:** Lightweight Local JSON
* **Environment Management:** `uv`
