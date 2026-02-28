import streamlit as st
import random

st.set_page_config(
    page_title="AI Travel Planner Pro",
    page_icon="✈️",
    layout="wide"
)

# -------------------------
# CUSTOM CSS FOR MODERN UI
# -------------------------
st.markdown("""
    <style>
    .main-title {
        font-size: 40px;
        font-weight: bold;
        text-align: center;
        color: #2E86C1;
    }
    .section-title {
        font-size: 24px;
        font-weight: bold;
        color: #1B4F72;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>AI Travel Recommendation System ✈️</div>", unsafe_allow_html=True)
st.write("### Intelligent, Budget-Optimized & Context-Aware Travel Planning")

# ---------------------------------------------------
# DATABASE
# ---------------------------------------------------

activities_db = {
    "Adventure": ["Trekking", "Scuba Diving", "Mountain Climbing", "River Rafting"],
    "Relaxation": ["Beach Walk", "Spa Therapy", "Sunset Cruise", "Lake Visit"],
    "Cultural": ["Museum Tour", "Heritage Walk", "Temple Visit", "Art Gallery"],
    "Backpacking": ["Street Exploration", "Public Transport Ride", "Local Market Visit"]
}

destination_info = {
    "Goa": {
        "season": "Best Season: November - February",
        "safety": "Moderate Safety Rating",
        "cost_index": "Medium Cost Destination"
    },
    "Manali": {
        "season": "Best Season: March - June",
        "safety": "High Safety Rating",
        "cost_index": "Budget Friendly Destination"
    },
    "Chennai": {
        "season": "Year-round Destination",
        "safety": "High Safety Rating",
        "cost_index": "Low Cost Index"
    }
}

quiz_db = {
    "Goa": [
        ("What is Goa famous for?", ["Beaches", "Mountains", "Deserts", "Forests"], "Beaches"),
        ("Best time to visit Goa?", ["Winter", "Summer", "Monsoon", "Autumn"], "Winter"),
        ("Popular activity in Goa?", ["Skiing", "Scuba Diving", "Camel Ride", "Safari"], "Scuba Diving"),
        ("Goa is located in which country?", ["India", "USA", "Brazil", "Spain"], "India"),
        ("Goa cuisine is influenced by?", ["Portuguese", "Chinese", "Arab", "French"], "Portuguese")
    ]
}

# ---------------------------------------------------
# SIDEBAR INPUT PANEL
# ---------------------------------------------------

st.sidebar.header("🧭 Enter Trip Details")

destination = st.sidebar.text_input("Destination")
budget = st.sidebar.number_input("Total Budget ($)", min_value=100)
duration = st.sidebar.number_input("Duration (Days)", min_value=1)

travel_type = st.sidebar.selectbox("Travel Type", ["Adventure", "Relaxation", "Cultural", "Backpacking"])
food_pref = st.sidebar.selectbox("Food Preference", ["Veg", "Non-Veg", "Local Cuisine"])
travel_style = st.sidebar.selectbox("Travel Style", ["Solo", "Friends", "Family"])
accommodation = st.sidebar.selectbox("Accommodation Type", ["Hostel", "Budget Hotel", "Homestay"])

description = st.sidebar.text_area("Describe your expectations")

generate = st.sidebar.button("🚀 Generate Intelligent Plan")

# ---------------------------------------------------
# SIMPLE NLP (KEYWORD-BASED CLASSIFICATION)
# ---------------------------------------------------

def detect_category(text, selected_type):
    text = text.lower()
    if "adventure" in text or "trek" in text:
        return "Adventure"
    elif "relax" in text or "peace" in text:
        return "Relaxation"
    elif "culture" in text or "history" in text:
        return "Cultural"
    elif "budget" in text or "cheap" in text:
        return "Backpacking"
    else:
        return selected_type

# ---------------------------------------------------
# MAIN OUTPUT
# ---------------------------------------------------

if generate:

    if not destination:
        st.warning("Please enter destination")
        st.stop()

    detected_category = detect_category(description, travel_type)

    # ---------------- Budget Allocation ----------------
    if budget < 500:
        stay_ratio = 0.3
        food_ratio = 0.3
        transport_ratio = 0.25
        activity_ratio = 0.15
    else:
        stay_ratio = 0.4
        food_ratio = 0.3
        transport_ratio = 0.2
        activity_ratio = 0.1

    stay_budget = budget * stay_ratio
    food_budget_total = budget * food_ratio
    transport_budget = budget * transport_ratio
    activity_budget = budget * activity_ratio
    daily_budget = budget / duration

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<div class='section-title'>🧠 AI Preference Analysis</div>", unsafe_allow_html=True)
        st.success(f"Detected Travel Category: {detected_category}")

        st.markdown("<div class='section-title'>💰 Budget Allocation</div>", unsafe_allow_html=True)
        st.write("🏨 Stay:", round(stay_budget, 2))
        st.progress(stay_ratio)
        st.write("🍽 Food:", round(food_budget_total, 2))
        st.progress(food_ratio)
        st.write("🚕 Transport:", round(transport_budget, 2))
        st.progress(transport_ratio)
        st.write("🎯 Activities:", round(activity_budget, 2))
        st.progress(activity_ratio)

    with col2:
        st.markdown("<div class='section-title'>🌍 Travel Advisory</div>", unsafe_allow_html=True)
        if destination in destination_info:
            info = destination_info[destination]
            st.info(info["season"])
            st.info(info["safety"])
            st.info(info["cost_index"])
        else:
            st.warning("No detailed advisory available.")

    # ---------------- Itinerary ----------------
    st.markdown("<div class='section-title'>📅 Generated Itinerary</div>", unsafe_allow_html=True)

    for day in range(1, duration + 1):
        activity = random.choice(activities_db[detected_category])
        with st.expander(f"Day {day} Plan"):
            st.write("Activity:", activity)
            st.write("Food Preference:", food_pref)
            st.write("Travel Style:", travel_style)
            st.write("Accommodation:", accommodation)
            st.write("Estimated Daily Budget:", round(daily_budget, 2))

    # ---------------- Quiz ----------------
    st.markdown("<div class='section-title'>🧠 Test Your Travel Knowledge</div>", unsafe_allow_html=True)

    if destination in quiz_db:
        score = 0
        for i, (question, options, answer) in enumerate(quiz_db[destination]):
            user_ans = st.radio(question, options, key=f"q{i}")
            if user_ans == answer:
                score += 1
        if st.button("Submit Quiz"):
            st.success(f"Your Score: {score}/5")
    else:
        st.write("Quiz not available for this destination.")