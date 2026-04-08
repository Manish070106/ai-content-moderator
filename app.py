import streamlit as st
import requests

# -------------------------------
# CONFIG (MUST BE FIRST)
# -------------------------------

st.set_page_config(page_title="AI Content Moderator", layout="wide")

st.markdown("""
<style>

/* 🌫️ Apple-style background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #0f172a, #020617);
}

/* Center content */
.block-container {
    max-width: 700px;
    margin: auto;
    padding-top: 40px;
}

/* Title */
h1 {
    text-align: center;
    font-size: 42px;
    font-weight: 600;
    color: #e5e7eb;
    letter-spacing: -0.5px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 15px;
    margin-top: -10px;
}

/* Glass card */
.glass-card {
    background: rgba(255, 255, 255, 0.04);
    border-radius: 14px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* Input */
textarea {
    border-radius: 10px !important;
    background: rgba(255,255,255,0.06) !important;
    color: white !important;
}

/* Button */
.stButton>button {
    border-radius: 10px;
    background: #111827;
    color: white;
    border: 1px solid rgba(255,255,255,0.1);
}

.stButton>button:hover {
    background: #1f2937;
}

/* Metrics */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.04);
    border-radius: 10px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)
# -------------------------------
# AUTH SYSTEM 🔐
# -------------------------------
if "users" not in st.session_state:
    st.session_state.users = {
        "admin": {"password": "1234", "role": "admin"}
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

if "username" not in st.session_state:
    st.session_state.username = None
# -------------------------------
# HISTORY STORAGE
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []
# -------------------------------
# PASSWORD VALIDATION
# -------------------------------
def is_valid_password(password):
    return len(password) >= 4

# -------------------------------
# LOGIN FUNCTION
# -------------------------------
def login(username, password):
    return username in st.session_state.users and \
           st.session_state.users[username]["password"] == password

# -------------------------------
# SIGNUP FUNCTION
# -------------------------------
def signup(username, password, role):
    if username in st.session_state.users:
        return False, "User already exists"
    if not is_valid_password(password):
        return False, "Password must be at least 4 characters"

    st.session_state.users[username] = {
        "password": password,
        "role": role
    }
    return True, "Signup successful"

# -------------------------------
# LOGIN PAGE 🌌 (WORKING SPACE UI)
# -------------------------------
st.markdown("""
<style>

/* Logo animation */
.logo {
    text-align: center;
    font-size: 50px;
    margin-top: 20px;
    animation: pulse 2s infinite;
}

/* Pulse effect */
@keyframes pulse {
    0% { transform: scale(1); text-shadow: 0 0 10px #00ffcc; }
    50% { transform: scale(1.1); text-shadow: 0 0 30px #00ffcc; }
    100% { transform: scale(1); text-shadow: 0 0 10px #00ffcc; }
}

/* Text fade-in */
.fade-in {
    opacity: 0;
    animation: fadeIn 2s ease forwards;
}

@keyframes fadeIn {
    to { opacity: 1; }
}

</style>

<div class="logo">🛡️</div>

<h1 class="fade-in" style='
    text-align:center;
    font-size:60px;
    font-weight:bold;
    color:#00ffcc;
    margin-top:10px;
'>
AI Content Moderation System
</h1>

<p class="fade-in" style='
    text-align:center;
    font-size:20px;
    color:gray;
    animation-delay: 1s;
'>
Secure • Smart • Real-Time AI Protection
</p>

""", unsafe_allow_html=True)
if not st.session_state.logged_in:




    tab1, tab2 = st.tabs(["Login", "Signup"])

    with tab1:
        username = st.text_input("👤 Username")
        password = st.text_input("🔑 Password", type="password")

        if st.button("Login"):
            if login(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = st.session_state.users[username]["role"]
                st.rerun()
            else:
                st.error("Invalid credentials ❌")

    with tab2:
        new_user = st.text_input("New Username")
        new_pass = st.text_input("New Password", type="password")
        role = st.selectbox("Role", ["user", "admin"])

        if st.button("Signup"):
            success, msg = signup(new_user, new_pass, role)
            if success:
                st.success(msg)
            else:
                st.error(msg)

    st.stop()
    

# -------------------------------
# BACKGROUND (MAIN APP)
# -------------------------------


# -------------------------------
# API CONFIG 🤖
# -------------------------------
API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-small"
HEADERS = {"Authorization": "Bearer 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"}

# -------------------------------
# SMART MODERATION
# -------------------------------
def smart_moderation(text):
    text_lower = text.lower()

    if any(word in text_lower for word in ["buy now", "click here", "free", "money"]):
        return "spam", "remove", "Spam detected", 0.95

    if any(word in text_lower for word in ["stupid", "idiot", "hate", "kill"]):
        return "toxic", "flag", "Offensive content", 0.92

    if any(word in text_lower for word in ["love", "great", "good", "nice"]):
        return "safe", "allow", "Positive content", 0.97

    return "safe", "allow", "Default safe response", 0.6



# ✅ 👉 PASTE YOUR CODE HERE 👇
# -------------------------------
# MAIN TITLE 🚀
# -------------------------------


# -------------------------------
# INPUT
# -------------------------------
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

user_input = st.text_area("Enter content to analyze")

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1,2,1])
with col2:
    run = st.button("Analyze", use_container_width=True)

if run:
    if user_input.strip() == "":
        st.warning("Please enter content")
    else:
        label, action, reason, confidence = smart_moderation(user_input)

        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3)
        c1.metric("Label", label)
        c2.metric("Action", action)
        c3.metric("Confidence", f"{int(confidence*100)}%")

st.markdown("</div>", unsafe_allow_html=True)


# -------------------------------
# BOTTOM USER + LOGOUT
# -------------------------------
st.markdown("---")

st.markdown(f"""
<p style='text-align:center; color:#64748b; font-size:13px;'>
{st.session_state.username} • {st.session_state.role}
</p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1,2,1])
with col2:
    if st.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()