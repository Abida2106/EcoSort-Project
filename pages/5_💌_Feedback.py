import streamlit as st

st.set_page_config(
    page_title="Feedback | EcoSort",
    page_icon="💌",
    layout="wide"
)

# =====================================
# CUSTOM STYLING
# =====================================

st.markdown("""
<style>

/* =====================================
   PAGE BACKGROUND
===================================== */

.stApp {
    background-color: #F7F7EF !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* =====================================
   GENERAL TEXT
===================================== */

.stMarkdown p,
.stMarkdown li,
.stMarkdown span {
    color: #294632 !important;
}

h1, h2, h3, h4, h5, h6 {
    color: #244B2E !important;
}

/* =====================================
   SIDEBAR BACKGROUND
===================================== */

section[data-testid="stSidebar"] {
    background: #F7F7EF !important;
    border-right: 1px solid #DCE7D6 !important;
}

section[data-testid="stSidebar"] > div {
    background: #F7F7EF !important;
}

/* =====================================
   SIDEBAR NAVIGATION
===================================== */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    padding: 25px 12px !important;
}

/* NAVIGATION LINKS */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
    border-radius: 12px !important;
    margin: 6px 0 !important;
    padding: 12px 14px !important;
    background: transparent !important;
    transition: all 0.2s ease;
}

/* NAVIGATION TEXT VISIBILITY */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a span,
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a p,
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a div {
    color: #244B2E !important;
    -webkit-text-fill-color: #244B2E !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

/* NAVIGATION ICONS */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] svg {
    color: #315C3B !important;
    fill: #315C3B !important;
    opacity: 1 !important;
}

/* HOVER EFFECT */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover {
    background: #E3EBDD !important;
}

/* ACTIVE PAGE */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #315C3B !important;
}

/* ACTIVE PAGE TEXT */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] span,
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] p,
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] div {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* ACTIVE PAGE ICON */

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* SIDEBAR DIVIDER */

section[data-testid="stSidebar"] hr {
    border-color: #DCE7D6 !important;
}

/* =====================================
   HERO TEXT
===================================== */

.hero-title {
    color: #244B2E !important;
    font-size: 52px;
    font-weight: 800;
    line-height: 1.15;
}

.hero-description {
    color: #54745A !important;
    font-size: 18px;
    line-height: 1.7;
}

/* =====================================
   METRIC CARDS
===================================== */

div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 24px 20px !important;
    border: 1px solid #DCE7D6;
    border-radius: 16px;
    box-shadow: 0 3px 12px rgba(36, 75, 46, 0.06);
}

/* METRIC LABEL */

div[data-testid="stMetric"] [data-testid="stMetricLabel"],
div[data-testid="stMetric"] [data-testid="stMetricLabel"] * {
    color: #54745A !important;
    -webkit-text-fill-color: #54745A !important;
}

/* METRIC VALUE */

div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
    color: #183D23 !important;
    -webkit-text-fill-color: #183D23 !important;
    font-size: 34px !important;
    font-weight: 800 !important;
}

/* METRIC DELTA */

div[data-testid="stMetric"] [data-testid="stMetricDelta"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] * {
    color: #426B49 !important;
    -webkit-text-fill-color: #426B49 !important;
}

/* =====================================
   BUTTONS
===================================== */

.stButton > button {
    background-color: #315C3B !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #244B2E !important;
}

/* =====================================
   CARDS
===================================== */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border-radius: 15px;
    border-color: #DCE7D6 !important;
}

/* =====================================
   DIVIDERS
===================================== */

hr {
    border-color: #DCE7D6;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("## 🌿 EcoSort")
st.caption("YOUR VOICE MATTERS")

st.write("")


# ==========================================
# HERO SECTION
# ==========================================

left, right = st.columns([1.5, 1])

with left:

    st.markdown("### 💌 WE WOULD LOVE TO HEAR FROM YOU")

    st.title("Share Your Thoughts.")

    st.write(
        "Your feedback helps us understand what works, "
        "what can improve, and how we can make EcoSort better."
    )

with right:

    with st.container(border=True):

        st.markdown("## 🌱")
        st.markdown("### Every Opinion Matters.")

        st.write(
            "A small suggestion can help create a better experience."
        )


st.write("")
st.divider()


# ==========================================
# FEEDBACK FORM
# ==========================================

st.markdown("## ✍️ Send Us Your Feedback")

st.write("Tell us about your experience using EcoSort.")

with st.form("feedback_form", clear_on_submit=True):

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    email = st.text_input(
        "Email Address",
        placeholder="Enter your email (optional)"
    )

    rating = st.selectbox(
        "How was your experience?",
        [
            "Select a rating",
            "⭐ Excellent",
            "😊 Good",
            "🙂 Average",
            "😕 Needs Improvement"
        ]
    )

    category = st.selectbox(
        "What is your feedback about?",
        [
            "Website Design",
            "Waste Identification",
            "User Experience",
            "Suggestions",
            "Other"
        ]
    )

    message = st.text_area(
        "Your Message",
        placeholder="Share your thoughts or suggestions...",
        height=150
    )

    submitted = st.form_submit_button(
        "Submit Feedback 💚",
        use_container_width=True
    )

    if submitted:

        if not name.strip():
            st.error("Please enter your name.")

        elif rating == "Select a rating":
            st.error("Please select a rating.")

        elif not message.strip():
            st.error("Please write your feedback.")

        else:

            st.success(
                "Thank you for sharing your feedback! 💚"
            )

            st.balloons()

            st.session_state["latest_feedback"] = {
                "name": name,
                "email": email,
                "rating": rating,
                "category": category,
                "message": message
            }


# ==========================================
# FEEDBACK CONFIRMATION
# ==========================================

if "latest_feedback" in st.session_state:

    st.write("")

    with st.container(border=True):

        st.markdown("### 💚 Thank You!")

        st.write(
            f"Thank you, **{st.session_state['latest_feedback']['name']}**. "
            "Your feedback has been received in this session."
        )


st.write("")
st.divider()


# ==========================================
# CLOSING SECTION
# ==========================================

with st.container(border=True):

    st.markdown("## 🌍 Together, We Grow Greener.")

    st.write(
        "Your ideas inspire us to keep improving. "
        "Thank you for being a part of EcoSort!"
    )


# ==========================================
# FOOTER
# ==========================================

st.write("")
st.divider()

st.markdown("### 🌿 EcoSort")
st.caption("Smarter Waste Management. Greener Tomorrow.")
st.caption("AI-Powered Waste Classification Project")