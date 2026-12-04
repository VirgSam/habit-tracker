from datetime import datetime, timezone
import random
import streamlit as st
import utils

# Page Configuration
st.set_page_config(
    page_title="Minimalist Habit & Routine Tracker", page_icon="🧘", layout="centered"
)

# Load data & check midnight reset
data = utils.load_data()
today_str = utils.check_midnight_reset(data)

st.title("Daily Habit & Routine Tracker")
st.write(f"**Date:** {today_str}")

# Ensure today's log exists in data['logs']
if today_str not in data["logs"]:
  data["logs"][today_str] = {}

# --- Section 1: Mind & Spirit Routine (Permanent Core) ---
st.header("🧠 Mind & Spirit Routine")
mind_habits = [
    "Vipassana Meditation (15 min)",
    "Stoic Reflection (Dichotomy of Control & Virtues)",
    "Judeo-Christian Prayer & Gratitude",
    "Intention Setting & Identity",
    "Goal Visualization & Mental Contrasting",
    "Evening Review (Pre-sleep)",
]

for habit in mind_habits:
  checked = data["logs"][today_str].get(habit, False)
  if st.checkbox(habit, value=checked, key=f"mind_{habit}"):
    data["logs"][today_str][habit] = True
  else:
    data["logs"][today_str][habit] = False


# --- Section 2: Body & Movement Track (Permanent Warmups & Strength) ---
st.header("💪 Body & Movement Track")

# Initialize random variations in Streamlit session state if they don't exist yet
if "random_jujutsu" not in st.session_state:
  jujutsu_pool = [
      "10 shrimp + 4 flat rolls",
      "10 Jacare crawls + 4 S-sits",
      "10 sit throughs + reverse/forward rolls",
  ]
  st.session_state.random_jujutsu = random.choice(jujutsu_pool)

# Button to re-roll daily variation
if st.button("🎲 Re-roll Jujutsu Drills Variation"):
  jujutsu_pool = [
      "10 shrimp + 4 flat rolls",
      "10 Jacare crawls + 4 S-sits",
      "10 sit throughs + reverse/forward rolls",
  ]
  st.session_state.random_jujutsu = random.choice(jujutsu_pool)
  st.rerun()

# Permanent Warmups & Strength Core list with reference notes
morning_warmups_and_strength = [
    (
        "Warm up 1: Neck rolls, Shoulder socket rolls/stretches, Elbow rolls,"
        " Wrist stretches"
    ),
    "Warm up 2: Hip rolls + Knee rolls + Toes crunches",
    (
        "Warm up 3 (Sitting): Ankle rolls + Straighten Knees, Toe touches"
        " (both & individual hands)"
    ),
    (
        "Warm up 4 (Sitting/Floor): Rockers (10/foot) + Cat/Cow (5 breaths) +"
        " Downward Dog (5 breaths) + Plank stances L/R + Plank knee-ins"
    ),
    "5 pull ups",
    "25 rocking push-ups (Ref: https://youtube.com/shorts/1viyfGpNPEU?feature=share)",
    "30 situps (3 levels) including 5 side variants (Ref: https://www.youtube.com/watch?v=9p7-YC91Q74)",
    f"Selected Jujutsu Drills: {st.session_state.random_jujutsu}",
    "15 mins Shadow Sparring",
    "Connor McEker Workout (Pull-ups, Squats, Dips, Leg Lifts, Deadlifts)",
]

for habit in morning_warmups_and_strength:
  checked = data["logs"][today_str].get(habit, False)
  if st.checkbox(habit, value=checked, key=f"body_{habit}"):
    data["logs"][today_str][habit] = True
  else:
    data["logs"][today_str][habit] = False


# --- Section 3: Yoga Section (Detailed breakdown with form notes) ---
st.subheader("🧘 Yoga Section (Caley Alyssa Instructions)")
st.caption(
    "Expand each note to check form cues and alignment targets for each pose."
)

yoga_poses = [
    ("5 breaths plow", "Lift legs overhead, toes toward the floor behind you."),
    (
        "5 breaths fish pose",
        (
            "Arch upper back, crown of the head resting lightly on the"
            " mat."
        ),
    ),
    (
        "5 breaths mountain pose",
        "Stand tall, engage thighs, tailbone down, shoulders relaxed.",
    ),
    (
        "5 cat cow",
        (
            "Inhale to drop belly and lift chest (cow); exhale to round spine"
            " and tuck chin (cat)."
        ),
    ),
    (
        "5 breaths downwards facing dog",
        "Inverted V-shape; work progressively towards heels touching the ground.",
    ),
    (
        "5 breaths plank",
        (
            "Stack shoulders over wrists, engage core and quads, straight line"
            " from head to heels."
        ),
    ),
    (
        "5 breaths chataranga",
        "Low push-up position, elbows tucked tight to ribs at 90 degrees.",
    ),
    (
        "5 breaths cobra",
        (
            "Low backbend, pelvis rooted to mat, lifting chest using upper back"
            " strength."
        ),
    ),
    (
        "5 breaths upward facing dog",
        "Straight arms, thighs lifted off the mat, chest shining forward.",
    ),
    ("5 breaths child pose", "Hips back to heels, forehead resting on the mat."),
    (
        "5 breaths crescent lunge",
        "High lunge, back leg strong and straight, arms reaching overhead.",
    ),
    (
        "5 breaths warrior 1",
        "Back heel pivoted down at 45 degrees, hips squared forward.",
    ),
    (
        "5 breaths warrior 3",
        "Balancing on one leg, torso and lifted leg parallel to the floor.",
    ),
    (
        "5 breaths warrior 2",
        "Wide stance, front knee bent over ankle, arms extended parallel.",
    ),
    (
        "5 breaths Ardra chandrasana",
        "Half moon pose, balancing on one hand/leg, stacking top hip and shoulder.",
    ),
    (
        "5 breaths Triangle pose",
        (
            "Straight front leg, reach forward, hinge down touching shin or"
            " floor."
        ),
    ),
    (
        "5 breaths Tree pose",
        (
            "Sole of foot placed on inner calf or thigh (avoiding the knee"
            " joint)."
        ),
    ),
    (
        "5 breaths Bridge pose",
        "Feet flat on floor hip-width apart, lift hips and press chest up.",
    ),
    (
        "5 breaths seated hip stretch 2-3 mins",
        "Deep seated outer hip or figure-four stretch.",
    ),
    (
        "5 breaths Shavasana 5 mins",
        "Complete corpse pose relaxation, letting go of all muscular tension.",
    ),
]

for pose, instruction in yoga_poses:
  cols = st.columns([0.85, 0.15])
  with cols[0]:
    checked = data["logs"][today_str].get(pose, False)
    if st.checkbox(pose, value=checked, key=f"yoga_{pose}"):
      data["logs"][today_str][pose] = True
    else:
      data["logs"][today_str][pose] = False
  with cols[1]:
    with st.popover("💡"):
      st.write(f"**Instruction:** {instruction}")

# Auto-save changes back to JSON
utils.save_data(data)

# --- Section 4: Live Progress Tracking ---
st.divider()
st.subheader("📊 Today's Progress")

all_habits = mind_habits + morning_warmups_and_strength + [p[0] for p in yoga_poses]
total_habits = len(all_habits)
completed_habits = sum(1 for h in all_habits if data["logs"][today_str].get(h, False))
progress = completed_habits / total_habits

st.progress(progress)
st.write(
    f"**Completed:** {completed_habits} of {total_habits} habits"
    f" ({int(progress * 100)}%)"
)

# --- Section 5: Analytics & Visualizations ---
st.divider()
st.subheader("📈 Analytics & Progress History")

df = utils.get_analytics_dataframe(data)

if not df.empty:
  # Metrics row
  col1, col2 = st.columns(2)
  with col1:
    current_streak = len(df[df["CompletionRate"] > 0])
    st.metric(label="Active Days Tracked", value=current_streak)
  with col2:
    avg_completion = (
        int(df["CompletionRate"].mean()) if not df.empty else 0
    )
    st.metric(label="Avg Completion Rate", value=f"{avg_completion}%")

  # View selector: Weekly vs Monthly
  view_mode = st.radio(
      "Select View", ["Weekly View", "Monthly View"], horizontal=True
  )

  if view_mode == "Weekly View":
    st.write("### Weekly Completion Trend (%)")
    # Filter last 7 days
    df_weekly = df.tail(7)
    st.line_chart(df_weekly.set_index("Date")["CompletionRate"])
  else:
    st.write("### Monthly Completion Trend (%)")
    # Filter last 30 days
    df_monthly = df.tail(30)
    st.line_chart(df_monthly.set_index("Date")["CompletionRate"])
else:
  st.info(
      "Complete some habits and check back here to see your progress graphs!"
  )
