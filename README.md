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
