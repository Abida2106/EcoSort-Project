import streamlit as st

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Waste Categories | EcoSort",
    page_icon="♻️",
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

header1, header2 = st.columns([3, 1])

with header1:
    st.markdown("## 🌿 EcoSort")

with header2:
    st.caption("♻️  YOUR WASTE LIBRARY")

st.divider()


# =====================================
# HERO SECTION
# =====================================

hero_left, hero_right = st.columns([2, 1], gap="large")

with hero_left:

    with st.container(border=True):

        st.markdown(
            '<div class="hero-marker"></div>',
            unsafe_allow_html=True
        )

        st.caption("♻️  EXPLORE • IDENTIFY • RECYCLE")

        st.title("Know Your Waste.\nMake Better Choices.")

        st.write(
            "Every type of waste has a different story. "
            "Explore the categories recognised by EcoSort "
            "and discover how small changes can create "
            "a cleaner, greener tomorrow."
        )

        st.write("")
        st.success("12 waste categories • One greener future")

with hero_right:

    with st.container(border=True):

        st.markdown(
            '<div class="hero-side-marker"></div>',
            unsafe_allow_html=True
        )

        st.markdown("## 🌍")

        st.markdown(
            "<h2 style='color:white;'>Think Green.</h2>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<h2 style='color:#DCEBD5;'>Live Clean.</h2>",
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            "<p style='color:#E1EBDD;'>"
            "A better planet begins with better waste decisions."
            "</p>",
            unsafe_allow_html=True
        )

        st.write("")
        st.markdown("🌱 ♻️ 🍃")


# =====================================
# STATISTICS
# =====================================

st.write("")
st.write("")

st.caption("ECOSORT AT A GLANCE")

c1, c2 = st.columns(2, gap="large")

with c1:

    with st.container(border=True):

        st.markdown(
            '<div class="stat-marker"></div>',
            unsafe_allow_html=True
        )

        st.markdown("## ♻️")

        st.caption("TOTAL CATEGORIES")

        st.markdown("### 12")

        st.caption("Different types of waste recognised")


with c2:

    with st.container(border=True):

        st.markdown(
            '<div class="stat-marker"></div>',
            unsafe_allow_html=True
        )

        st.markdown("## 🌍")

        st.caption("OUR FOCUS")

        st.markdown("### Sustainability")

        st.caption("Building a cleaner and greener tomorrow")


st.write("")
st.divider()


# =====================================
# WASTE CATEGORY DATA
# =====================================

categories = [

    {
        "icon": "🍃",
        "name": "Biological",
        "description": "Organic waste such as food scraps, leaves and other biodegradable materials.",
        "example": "Food waste, fruit peels, leaves"
    },

    {
        "icon": "🫙",
        "name": "Brown Glass",
        "description": "Brown-coloured glass materials that can be collected and recycled.",
        "example": "Brown glass bottles and jars"
    },

    {
        "icon": "📦",
        "name": "Cardboard",
        "description": "Paper-based packaging materials that can be reused or recycled.",
        "example": "Boxes and packaging cartons"
    },

    {
        "icon": "👕",
        "name": "Clothes",
        "description": "Used textile materials that can be donated, reused or recycled.",
        "example": "Shirts, jeans and fabric"
    },

    {
        "icon": "🟢",
        "name": "Green Glass",
        "description": "Green-coloured glass containers suitable for glass recycling.",
        "example": "Green glass bottles"
    },

    {
        "icon": "🥫",
        "name": "Metal",
        "description": "Metal waste that can often be recovered and recycled.",
        "example": "Tin cans and metal containers"
    },

    {
        "icon": "📄",
        "name": "Paper",
        "description": "Paper materials that can be collected and processed for recycling.",
        "example": "Newspapers, notebooks and paper sheets"
    },

    {
        "icon": "🧴",
        "name": "Plastic",
        "description": "Plastic materials that require proper sorting and disposal.",
        "example": "Plastic bottles and containers"
    },

    {
        "icon": "👟",
        "name": "Shoes",
        "description": "Footwear that may be reused, donated or processed through textile recovery.",
        "example": "Sneakers, sandals and footwear"
    },

    {
        "icon": "🗑️",
        "name": "Trash",
        "description": "General waste that may not fit into the other classification categories.",
        "example": "Mixed or non-recyclable waste"
    },

    {
        "icon": "⚪",
        "name": "White Glass",
        "description": "Clear or white glass materials that can be sorted for recycling.",
        "example": "Clear glass bottles and jars"
    },

    {
        "icon": "🔋",
        "name": "Battery",
        "description": "Used batteries that require special handling and proper disposal.",
        "example": "Household and rechargeable batteries"
    }

]


# =====================================
# CATEGORY GALLERY
# =====================================

st.write("")

st.caption("THE WASTE LIBRARY")

st.header("🌱 Explore All Categories")

st.write(
    "Get familiar with the different waste materials "
    "EcoSort can recognise."
)

st.write("")

cols = st.columns(3, gap="large")

for index, category in enumerate(categories):

    with cols[index % 3]:

        with st.container(border=True):

            st.markdown(
                '<div class="category-marker"></div>',
                unsafe_allow_html=True
            )

            st.markdown(f"## {category['icon']}")

            st.subheader(category["name"])

            st.write(category["description"])

            st.divider()

            st.caption("EXAMPLES")

            st.markdown(
                f"**{category['example']}**"
            )

    if (index + 1) % 3 == 0:
        st.write("")


# =====================================
# RESPONSIBLE WASTE MANAGEMENT
# =====================================

st.write("")
st.divider()

st.caption("A GREENER TOMORROW STARTS TODAY")

st.header("🌍 A Small Step Towards a Greener Planet")

st.write("""
Understanding waste is the first step towards managing it
responsibly. By identifying different waste materials,
we can make better decisions about reuse, recycling
and proper disposal.
""")

st.write("")

with st.container(border=True):

    st.markdown(
        '<div class="remember-marker"></div>',
        unsafe_allow_html=True
    )

    st.markdown("## 💚 Remember")

    st.subheader(
        "Reduce what you use. Reuse what you can."
    )

    st.write(
        "Recycle what is suitable. Every small action "
        "contributes to a healthier planet."
    )


# =====================================
# FOOTER
# =====================================

st.write("")
st.divider()

footer1, footer2 = st.columns([2, 1])

with footer1:
    st.markdown("## 🌿 EcoSort")
    st.caption("Smarter Waste Management. Greener Tomorrow.")

with footer2:
    st.caption("MADE FOR A GREENER FUTURE")
    st.caption("AI-Powered Waste Classification Project")