import streamlit as st

st.set_page_config(
    page_title="EcoSort | Home",
    page_icon="🌿",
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


# =====================================
# HEADER
# =====================================

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("## 🌿 EcoSort")

with col2:
    st.markdown(
        "<p style='text-align:right; color:#54745A;'>"
        "SMARTER WASTE MANAGEMENT"
        "</p>",
        unsafe_allow_html=True
    )

st.divider()


# =====================================
# HERO SECTION
# =====================================

left, right = st.columns([1.3, 1], gap="large")

with left:

    st.write("")

    st.markdown(
        """
        <div class="hero-title">
            Give your waste<br>
            a second life.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p class="hero-description">
            Discover a smarter approach to waste management.
            Let artificial intelligence identify your waste
            and help you make more sustainable choices.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    if st.button("🤖 Identify Your Waste"):
        st.switch_page("pages/2_🤖_Identify_Waste.py")


with right:

    st.write("")

    with st.container(border=True):

        st.markdown("## 🌍")

        st.markdown("### Think Green.")
        st.markdown("### Live Clean.")

        st.write(
            "Every small action creates a better tomorrow."
        )


# =====================================
# PROJECT STATISTICS
# =====================================

st.write("")

st.markdown(
    """
    <h2 style="text-align:center;">
        EcoSort at a Glance
    </h2>

    <p style="text-align:center;">
        A quick look at what powers our waste classification system.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("♻️ Waste Categories", "12")

with c2:
    st.metric("🖼️ Training Images", "12,412")

with c3:
    st.metric("🧪 Testing Images", "3,103")

with c4:
    st.metric("🧠 AI Technology", "CNN")


# =====================================
# HOW IT WORKS
# =====================================

st.write("")

st.markdown(
    """
    <h2 style="text-align:center;">
        How EcoSort Works
    </h2>

    <p style="text-align:center;">
        Three simple steps to identify your waste.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

step1, step2, step3 = st.columns(3, gap="large")

with step1:
    with st.container(border=True):
        st.markdown("## 📤")
        st.markdown("### 01. Upload")
        st.write(
            "Upload an image of the waste item you want to identify."
        )

with step2:
    with st.container(border=True):
        st.markdown("## 🔍")
        st.markdown("### 02. Analyse")
        st.write(
            "Our trained CNN model analyses the uploaded image."
        )

with step3:
    with st.container(border=True):
        st.markdown("## 🌱")
        st.markdown("### 03. Identify")
        st.write(
            "Get the predicted waste category and confidence score."
        )


# =====================================
# WASTE CATEGORIES
# =====================================

st.write("")

st.markdown(
    """
    <h2 style="text-align:center;">
        Explore Waste Categories
    </h2>

    <p style="text-align:center;">
        EcoSort can recognise 12 different types of waste.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

categories = [
    ("🍃", "Biological"),
    ("📦", "Cardboard"),
    ("👕", "Clothes"),
    ("🫙", "Glass"),
    ("🥫", "Metal"),
    ("📄", "Paper"),
    ("🧴", "Plastic"),
    ("👟", "Shoes")
]

cols = st.columns(4, gap="medium")

for index, (icon, category) in enumerate(categories):

    with cols[index % 4]:

        with st.container(border=True):

            st.markdown(f"## {icon}")

            st.markdown(f"### {category}")

st.write("")

if st.button("Explore All Categories →"):
    st.switch_page("pages/3_♻️_Waste_Categories.py")


# =====================================
# ABOUT ECOSORT
# =====================================

st.write("")

st.markdown(
    """
    <h2 style="text-align:center;">
        About EcoSort
    </h2>
    """,
    unsafe_allow_html=True
)

st.write("")

with st.container(border=True):

    about1, about2 = st.columns([1.5, 1])

    with about1:

        st.markdown("### 🌿 Technology for a Cleaner Tomorrow")

        st.write(
            """
            EcoSort is an AI-powered waste classification system
            developed using Computer Vision and Deep Learning.

            It uses a Convolutional Neural Network (CNN) to analyse
            uploaded images and predict their waste category.

            Our goal is to make waste identification simpler and
            encourage more responsible waste management.
            """
        )

    with about2:

        st.markdown("### 💚 Our Mission")

        st.write(
            """
            Making waste identification accessible, simple,
            and smarter through artificial intelligence.
            """
        )


# =====================================
# FOOTER
# =====================================

st.write("")
st.divider()

st.markdown("### 🌿 EcoSort")

st.caption("Smarter Waste Management. Greener Tomorrow.")

st.caption("AI-Powered Waste Classification Project")