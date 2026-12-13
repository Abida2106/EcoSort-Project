import streamlit as st

st.set_page_config(
    page_title="About EcoSort",
    page_icon="🌱",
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
st.caption("ABOUT OUR PROJECT")

st.write("")


# ==========================================
# HERO SECTION
# ==========================================

left, right = st.columns([1.5, 1])

with left:
    st.markdown("### GET TO KNOW ECOSORT")

    st.title("A Cleaner Planet Starts With Better Choices.")

    st.write(
        "EcoSort is an AI-powered waste classification project "
        "designed to make waste identification easier and more accessible."
    )

    st.write(
        "Simply upload an image of waste, and EcoSort's trained "
        "image classification model predicts which category it belongs to."
    )

with right:
    with st.container(border=True):
        st.markdown("## 🌍")
        st.markdown("### Think Green.")
        st.markdown("### Live Clean.")
        st.write(
            "Small changes in the way we manage waste can "
            "make a meaningful difference."
        )


st.write("")
st.divider()


# ==========================================
# OUR MISSION
# ==========================================

st.markdown("## 🌱 Our Mission")

st.write(
    "Our mission is to encourage responsible waste management "
    "by helping people understand different types of waste "
    "and make more informed disposal and recycling choices."
)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### ♻️")
        st.markdown("#### Awareness")
        st.write(
            "Help users recognise different categories of waste."
        )

with col2:
    with st.container(border=True):
        st.markdown("### 🤖")
        st.markdown("#### Technology")
        st.write(
            "Use image classification to make waste identification easier."
        )

with col3:
    with st.container(border=True):
        st.markdown("### 🌍")
        st.markdown("#### Sustainability")
        st.write(
            "Promote responsible habits for a cleaner environment."
        )


st.write("")
st.divider()


# ==========================================
# HOW ECOSORT WORKS
# ==========================================

st.markdown("## ⚙️ How Does EcoSort Work?")

st.write(
    "EcoSort uses a trained Convolutional Neural Network (CNN) "
    "to analyse uploaded waste images and predict their categories."
)

st.write("")

step1, step2, step3 = st.columns(3)

with step1:
    with st.container(border=True):
        st.markdown("## 01")
        st.markdown("### 📤 Upload")
        st.write(
            "Choose an image of the waste you want to identify."
        )

with step2:
    with st.container(border=True):
        st.markdown("## 02")
        st.markdown("### 🧠 Analyse")
        st.write(
            "The trained CNN model analyses the uploaded image."
        )

with step3:
    with st.container(border=True):
        st.markdown("## 03")
        st.markdown("### ✅ Identify")
        st.write(
            "EcoSort displays the predicted waste category and confidence score."
        )


st.write("")
st.divider()


# ==========================================
# PROJECT HIGHLIGHTS
# ==========================================

st.markdown("## 📊 Project Highlights")

m1, m2, m3, m4 = st.columns(4)

m1.metric("Waste Categories", "12")
m2.metric("Training Images", "12,412")
m3.metric("Testing Images", "3,103")
m4.metric("Model", "CNN")

st.write("")
st.divider()


# ==========================================
# TECHNOLOGY
# ==========================================

st.markdown("## 💻 Technology Behind EcoSort")

st.write(
    "The project combines machine learning, image processing, "
    "and web development to provide an interactive waste classification experience."
)

tech1, tech2, tech3 = st.columns(3)

with tech1:
    with st.container(border=True):
        st.markdown("### 🐍 Python")
        st.write("Used for model development and application logic.")

with tech2:
    with st.container(border=True):
        st.markdown("### 🧠 TensorFlow")
        st.write("Used to build and run the CNN image classification model.")

with tech3:
    with st.container(border=True):
        st.markdown("### 🎨 Streamlit")
        st.write("Used to create the interactive web application.")


st.write("")
st.divider()


# ==========================================
# FINAL MESSAGE
# ==========================================

with st.container(border=True):
    st.markdown("## 🌿 Every Choice Matters.")
    st.write(
        "Understanding waste is the first step towards managing it better. "
        "Let's make thoughtful choices and work towards a greener tomorrow."
    )


# ==========================================
# FOOTER
# ==========================================

st.write("")
st.divider()

st.markdown("### 🌿 EcoSort")
st.caption("Smarter Waste Management. Greener Tomorrow.")
st.caption("AI-Powered Waste Classification Project")