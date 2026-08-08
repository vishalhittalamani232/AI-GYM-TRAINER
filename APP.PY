import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Gym Trainer",
    page_icon="🏋️",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🏋️ AI Gym Trainer")
st.write("Welcome! Ask me anything about fitness, workouts, diet, BMI, or healthy habits.")

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 Hello! I'm your AI Gym Trainer.\n\n"
                "You can ask:\n"
                "- Beginner workout\n"
                "- Weight loss\n"
                "- Muscle gain\n"
                "- Diet tips\n"
                "- BMI\n"
                "- Warm-up\n"
                "- Home workout"
            ),
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# AI Response Function
# -----------------------------
def ai_reply(text):
    text = text.lower()

    if "hello" in text or "hi" in text:
        return "👋 Hello! How can I help with your fitness today?"

    elif "beginner" in text:
        return """
### 🏋 Beginner Workout
- 10 Squats
- 10 Push-ups
- 20 Jumping Jacks
- 30 Second Plank
- 15 Lunges

Repeat 3 rounds.
"""

    elif "weight" in text or "loss" in text:
        return """
### 🔥 Weight Loss Plan
- Walk or Jog: 30 minutes
- Cycling: 20 minutes
- Drink 3 liters of water
- Eat more vegetables
- Avoid sugary drinks
"""

    elif "muscle" in text or "gain" in text:
        return """
### 💪 Muscle Gain Plan
- Bench Press
- Squats
- Deadlift
- Pull-ups
- Eat protein-rich foods
- Sleep 8 hours
"""

    elif "diet" in text or "food" in text:
        return """
### 🥗 Healthy Diet
Breakfast:
- Oats
- Eggs
- Milk

Lunch:
- Rice
- Chicken or Dal
- Vegetables

Dinner:
- Chapati
- Paneer or Fish
- Salad
"""

    elif "bmi" in text:
        return """
### 📏 BMI Formula

BMI = Weight (kg) / Height² (m)

BMI Range:
- Underweight: <18.5
- Normal: 18.5–24.9
- Overweight: 25–29.9
- Obese: 30+
"""

    elif "warm" in text:
        return """
### 🤸 Warm-up
- Arm Circles
- High Knees
- Jumping Jacks
- Neck Rotation
- Stretching
"""

    elif "home" in text:
        return """
### 🏠 Home Workout
- Push-ups
- Squats
- Plank
- Mountain Climbers
- Burpees
"""

    elif "protein" in text:
        return """
### 🍗 Protein Sources
- Eggs
- Chicken
- Fish
- Milk
- Paneer
- Lentils
- Soybeans
"""

    elif "water" in text:
        return "💧 Drink at least 2.5–3 liters of water every day."

    elif "sleep" in text:
        return "😴 Sleep for 7–9 hours every night for better recovery."

    elif "cardio" in text:
        return """
### ❤️ Cardio Exercises
- Running
- Cycling
- Swimming
- Skipping Rope
- Brisk Walking
"""

    elif "stretch" in text:
        return """
### 🧘 Stretching
- Hamstring Stretch
- Quad Stretch
- Shoulder Stretch
- Back Stretch
"""

    elif "thanks" in text:
        return "😊 You're welcome! Stay healthy and keep exercising."

    elif "bye" in text:
        return "👋 Goodbye! Have a great workout."

    else:
        return """
I can help you with:

🏋 Beginner Workout

💪 Muscle Gain

🔥 Weight Loss

🥗 Diet Plans

📏 BMI

🤸 Warm-up

🏠 Home Workout

❤️ Cardio

💧 Water Intake

😴 Sleep

Type any of these topics to get started.
"""

# -----------------------------
# Chat Input
# -----------------------------
user_input = st.chat_input("Ask your fitness question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    answer = ai_reply(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)