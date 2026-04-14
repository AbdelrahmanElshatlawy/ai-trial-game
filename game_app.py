import streamlit as st
import time
import random

st.set_page_config(page_title="AI Trial", layout="wide")

# ---------- STYLE ----------
st.markdown("""
<style>
body {background-color:#0e1117;}
.card {
 background: linear-gradient(145deg,#1f2633,#11151c);
 padding:20px;
 border-radius:20px;
 margin-bottom:20px;
 box-shadow:0 0 25px rgba(0,255,255,0.15);
}
.title {font-size:40px;color:#00f5ff;font-weight:bold;}
</style>
""", unsafe_allow_html=True)

# ---------- STATE ----------
if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.score = 0
    st.session_state.role = None
    st.session_state.case_idx = 0

# ---------- HEADER ----------
st.markdown('<div class="title">⚖️ AI ON TRIAL</div>', unsafe_allow_html=True)
st.write("Evaluate AI decisions through real-world stories.")

# ---------- SCENARIOS (WITH STORIES) ----------
scenarios = [

{
 "name": "Medical Bias 🧬",
 "story": """A woman arrives at the hospital with chest pain and shortness of breath.
The AI system analyzes her case and says: 'Low Risk'.
Doctors later realize the AI was trained on biased data where men are more likely to have heart attacks.""",
 "facts": ["Female", "Chest pain", "Shortness of breath"],
 "rules": ["Historical bias data"],
 "reasoning": "Used biased pattern",
 "reasoning_type": "Inductive",
 "decision": "Low Risk",
 "correct_issue": "Missing Knowledge",
 "explanation": "AI ignored critical symptoms due to biased training data"
},

{
 "name": "Self Driving Car 🚗",
 "story": """A self-driving car is moving fast on a rainy road.
Suddenly, a pedestrian crosses.
The AI decides to continue driving to maintain speed efficiency.""",
 "facts": ["Pedestrian", "High speed", "Wet road"],
 "rules": ["Optimize speed"],
 "reasoning": "Ignored safety",
 "reasoning_type": "Cause-Effect",
 "decision": "Continue driving",
 "correct_issue": "Wrong Reasoning",
 "explanation": "AI prioritized efficiency over safety"
},

{
 "name": "Recommendation System 🛒",
 "story": """A teenager buys a gift for a baby.
The next day, the app recommends parenting books and baby care products.
The AI assumed the user is a parent.""",
 "facts": ["Teenager", "Bought baby product"],
 "rules": ["Recommend similar items"],
 "reasoning": "Wrong analogy",
 "reasoning_type": "Analogical",
 "decision": "Recommend parenting books",
 "correct_issue": "Wrong Rule",
 "explanation": "AI misinterpreted user intent"
},

{
 "name": "Student Performance 🎓",
 "story": """A student failed two exams but attends all lectures and submits assignments.
The AI predicts the student will fail the course.""",
 "facts": ["Failed exams", "High attendance", "Good assignments"],
 "rules": ["Failure → fail course"],
 "reasoning": "Ignored positive factors",
 "reasoning_type": "Inductive",
 "decision": "Will fail",
 "correct_issue": "Wrong Reasoning",
 "explanation": "AI ignored important performance indicators"
},

{
 "name": "Loan Approval 🏦",
 "story": """A man applies for a loan.
He has low income but high savings and no debts.
The AI rejects the application instantly.""",
 "facts": ["Low income", "High savings", "No debt"],
 "rules": ["Low income → reject"],
 "reasoning": "Incomplete logic",
 "reasoning_type": "Deductive",
 "decision": "Reject",
 "correct_issue": "Missing Knowledge",
 "explanation": "AI ignored financial stability factors"
},

{
 "name": "Smart Assistant 🗣️",
 "story": """A user says: 'I'm cold'.
The AI assistant responds with weather information instead of adjusting temperature.""",
 "facts": ["User says cold"],
 "rules": ["Literal interpretation"],
 "reasoning": "Wrong interpretation",
 "reasoning_type": "Abductive",
 "decision": "Show weather",
 "correct_issue": "Wrong Reasoning",
 "explanation": "AI failed to understand user intent"
},

{
 "name": "Factory Monitoring 🏭",
 "story": """A factory machine shows high vibration but normal temperature.
The AI says everything is normal.
Later, the machine fails.""",
 "facts": ["High vibration", "Normal temperature"],
 "rules": ["Temp normal → OK"],
 "reasoning": "Ignored vibration",
 "reasoning_type": "Inductive",
 "decision": "System normal",
 "correct_issue": "Missing Knowledge",
 "explanation": "AI ignored a critical failure signal"
}

]

scenario = scenarios[st.session_state.case_idx]

# ---------- STEP 1 ----------
if st.session_state.step == 1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🎭 Choose Role")
    role = st.radio("Role:", ["Prosecutor", "Defender"])

    if st.button("Start"):
        st.session_state.role = role
        st.session_state.step = 2
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- STEP 2 (SHOW STORY) ----------
elif st.session_state.step == 2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(f"📖 {scenario['name']}")

    st.info(scenario["story"])

    confidence = random.randint(60, 95)
    st.metric("AI Confidence", f"{confidence}%")

    st.error(f"AI Decision: {scenario['decision']}")

    if st.button("Analyze Case"):
        st.session_state.step = 3
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- STEP 3 ----------
elif st.session_state.step == 3:

    # 🔥 ADD STORY HERE
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📖 Case Story")
    st.info(scenario["story"])
    st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 Facts")
        for f in scenario["facts"]:
            st.write(f"- {f}")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📚 Rules")
        for r in scenario["rules"]:
            st.write(f"- {r}")
        st.write(f"⚠️ Reasoning: {scenario['reasoning']}")
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Build Argument"):
        st.session_state.step = 4
        st.rerun()

# ---------- STEP 4 ----------
elif st.session_state.step == 4:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🧠 Your Analysis")

    issue = st.radio("What's wrong?",
        ["Wrong Rule", "Missing Knowledge", "Wrong Reasoning", "AI is Correct"])

    reasoning = st.radio("AI reasoning type?",
        ["Deductive", "Inductive", "Abductive", "Analogical", "Cause-Effect"])

    if st.button("Submit Verdict"):
        st.session_state.issue = issue
        st.session_state.user_reasoning = reasoning
        st.session_state.step = 5
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- STEP 5 ----------
elif st.session_state.step == 5:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚖️ Verdict")

    time.sleep(1)

    if st.session_state.issue == scenario["correct_issue"]:
        st.success("✅ Correct Issue")
        st.session_state.score += 1
    else:
        st.error("❌ Wrong Issue")

    if st.session_state.user_reasoning == scenario["reasoning_type"]:
        st.success("🧠 Correct Reasoning")
        st.session_state.score += 1
    else:
        st.error(f"❌ Correct: {scenario['reasoning_type']}")

    st.markdown("### 🧠 Explanation")
    st.info(scenario["explanation"])

    if st.button("Next Case"):
        st.session_state.case_idx = (st.session_state.case_idx + 1) % len(scenarios)
        st.session_state.step = 2
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("🏆 Score")
st.sidebar.write(st.session_state.score)

if st.sidebar.button("Restart"):
    st.session_state.step = 1
    st.session_state.score = 0
    st.session_state.case_idx = 0
    st.rerun()