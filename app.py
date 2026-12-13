import streamlit as st

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="EcoSort",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# GLOBAL SIDEBAR STYLING
# =====================================

st.markdown("""
<style>

/* Sidebar background */
section[data-testid="stSidebar"] {
    background-color: #F0F3E9 !important;
    border-right: 1px solid #DCE7D6 !important;
}

/* Navigation links */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
    color: #294632 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 10px !important;
    transition: background-color 0.2s ease;
}

/* Navigation text */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a span {
    color: #294632 !important;
}

/* Hover effect */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover {
    background-color: #DCE7D6 !important;
}

/* Active page background */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #315C3B !important;
    border-radius: 10px !important;
}

/* Active page text and icon */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* Sidebar general text */
section[data-testid="stSidebar"] p {
    color: #294632 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# MULTIPAGE NAVIGATION
# =====================================

pages = {
    "🌿 ECOSORT": [

        st.Page(
            "pages/1_🏡_Home.py",
            title="Home",
            icon="🏡",
            default=True
        ),

        st.Page(
            "pages/2_🤖_Identify_Waste.py",
            title="Identify Waste",
            icon="🤖"
        ),

        st.Page(
            "pages/3_♻️_Waste_Categories.py",
            title="Waste Categories",
            icon="♻️"
        ),

        st.Page(
            "pages/4_🌱_About_EcoSort.py",
            title="About EcoSort",
            icon="🌱"
        ),

        st.Page(
            "pages/5_💌_Feedback.py",
            title="Feedback",
            icon="💌"
        )

    ]
}


# =====================================
# NAVIGATION
# =====================================

navigation = st.navigation(
    pages,
    position="sidebar"
)


# =====================================
# GLOBAL HEADER
# =====================================

header1, header2 = st.columns([3, 1])

with header1:
    st.markdown("## 🌿 EcoSort")

with header2:
    st.markdown(
        """
        <p style="
            text-align:right;
            font-weight:600;
            color:#315C3B;
        ">
            AI WASTE CLASSIFICATION
        </p>
        """,
        unsafe_allow_html=True
    )

st.divider()


# =====================================
# RUN SELECTED PAGE
# =====================================

navigation.run()