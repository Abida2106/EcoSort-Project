import streamlit as st
from pathlib import Path
from PIL import Image
from io import BytesIO
import sys

# =====================================
# PROJECT PATH
# =====================================

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))


# =====================================
# MODEL LOADING
# =====================================

@st.cache_resource
def load_mixed_detector():

    from huggingface_hub import hf_hub_download
    from ultralytics import YOLO

    model_path = hf_hub_download(
        repo_id="raneemsadeh/biaeye-yolo11s",
        filename="best.pt"
    )

    return YOLO(model_path)


# =====================================
# CUSTOM STYLING
# =====================================

st.markdown("""
<style>

/* Main page */

.stApp {
    background-color: #F7F7EF !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 1rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #244B2E !important;
}

.stMarkdown p,
.stMarkdown li {
    color: #294632;
}


/* Radio buttons */

.stRadio label {
    color: #294632 !important;
    font-weight: 500;
}


/* File uploader */

[data-testid="stFileUploader"] {
    background-color: #315C3B !important;
    border: 1px solid #315C3B !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #315C3B !important;
    border: 1px dashed #FFFFFF !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploaderDropzoneInstructions"],
[data-testid="stFileUploaderDropzoneInstructions"] *,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span {
    color: #FFFFFF !important;
}

[data-testid="stFileUploader"] button {
    background-color: #244B2E !important;
    color: #FFFFFF !important;
    border: 1px solid #FFFFFF !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] button * {
    color: #FFFFFF !important;
}


/* Image caption */

[data-testid="stImage"] figcaption {
    color: #315C3B !important;
    font-size: 14px !important;
    font-weight: 600 !important;
}


/* Spinner */

.stSpinner,
.stSpinner p,
.stSpinner span {
    color: #315C3B !important;
    font-size: 16px !important;
}


/* Buttons */

.stButton > button {
    background-color: #315C3B !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.5rem !important;
    font-weight: 600 !important;
}

.stButton > button * {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #244B2E !important;
}


/* Containers */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border-radius: 15px !important;
    border-color: #DCE7D6 !important;
}


/* Dividers */

hr {
    border-color: #DCE7D6 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# HERO SECTION
# =====================================

st.markdown("### 🌱 SMART WASTE IDENTIFICATION")

st.markdown("""
<h1 style="
    font-size:46px;
    color:#244B2E;
    font-weight:700;
    margin-bottom:10px;
">
    Let's identify your waste.
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style="
    font-size:18px;
    color:#526B56;
    line-height:1.8;
    max-width:750px;
">
    Upload an image and let EcoSort analyse it.
    Identify individual waste items or detect multiple
    waste objects in a single image.
</p>
""", unsafe_allow_html=True)

st.write("")
st.divider()


# =====================================
# DETECTION MODE
# =====================================

st.markdown("## Choose Detection Mode")

mode = st.radio(
    " ",
    ["Single Waste", "Mixed Waste"],
    horizontal=True,
    key="detection_mode"
)


# Clear results when mode changes

if "previous_mode" not in st.session_state:
    st.session_state["previous_mode"] = mode

if st.session_state["previous_mode"] != mode:

    st.session_state.pop("waste_result", None)
    st.session_state["previous_mode"] = mode


# =====================================
# IMAGE UPLOAD
# =====================================

st.write("")

st.markdown("## 📤 Upload Your Image")

uploaded_file = st.file_uploader(
    "Choose a waste image",
    type=["jpg", "jpeg", "png"],
    key="waste_image"
)


# =====================================
# CLEAR RESULTS WHEN IMAGE CHANGES
# =====================================

if "last_uploaded_file" not in st.session_state:
    st.session_state["last_uploaded_file"] = None

current_file = (
    uploaded_file.getvalue()
    if uploaded_file is not None
    else None
)

if current_file != st.session_state["last_uploaded_file"]:

    st.session_state.pop("waste_result", None)
    st.session_state["last_uploaded_file"] = current_file


# =====================================
# IMAGE PREVIEW
# =====================================

if uploaded_file is not None:

    try:

        image = Image.open(
            BytesIO(uploaded_file.getvalue())
        ).convert("RGB")

        st.write("")
        st.divider()

        st.markdown("## 🖼️ Your Uploaded Image")

        preview_col, details_col = st.columns(
            [1.2, 0.8],
            gap="large"
        )

        with preview_col:

            with st.container(border=True):

                st.image(
                    image,
                    caption="Uploaded Waste Image",
                    width="stretch"
                )

        with details_col:

            with st.container(border=True):

                st.markdown("### 🌿 Ready for analysis?")

                if mode == "Single Waste":

                    st.write(
                        "EcoSort V4 is ready to identify your waste category."
                    )

                else:

                    st.write(
                        "EcoSort will detect multiple objects and classify them."
                    )

                st.write("")


                # =====================================
                # IDENTIFY BUTTON
                # =====================================

                if st.button(
                    "🔍 Identify Waste",
                    width="stretch",
                    key="identify_waste_button"
                ):

                    st.session_state.pop("waste_result", None)

                    try:

                        # =====================================
                        # SINGLE WASTE
                        # =====================================

                        if mode == "Single Waste":

                            with st.spinner(
                                "EcoSort AI is classifying your image..."
                            ):

                                # Load classifier only when needed
                                from predict import predict_image

                                predicted_class, confidence = predict_image(
                                    image
                                )

                                st.session_state["waste_result"] = {
                                    "mode": "single",
                                    "category": predicted_class,
                                    "confidence": float(confidence)
                                }


                        # =====================================
                        # MIXED WASTE
                        # =====================================

                        else:

                            with st.spinner(
                                "Detecting and classifying waste objects..."
                            ):

                                # Load classifier only when needed
                                from predict import predict_image

                                # Load YOLO detector
                                model = load_mixed_detector()

                                results = model.predict(
                                    source=image,
                                    imgsz=640,
                                    conf=0.10,
                                    iou=0.45,
                                    device="cpu",
                                    verbose=False
                                )

                                result = results[0]
                                detections = []

                                if (
                                    result.boxes is not None
                                    and len(result.boxes) > 0
                                ):

                                    for box in result.boxes:

                                        x1, y1, x2, y2 = map(
                                            int,
                                            box.xyxy[0].tolist()
                                        )

                                        x1 = max(
                                            0, min(x1, image.width)
                                        )

                                        x2 = max(
                                            0, min(x2, image.width)
                                        )

                                        y1 = max(
                                            0, min(y1, image.height)
                                        )

                                        y2 = max(
                                            0, min(y2, image.height)
                                        )

                                        if x2 <= x1 or y2 <= y1:
                                            continue

                                        cropped_object = image.crop(
                                            (x1, y1, x2, y2)
                                        )

                                        category, confidence = predict_image(
                                            cropped_object
                                        )

                                        detections.append({
                                            "category": category,
                                            "confidence": float(confidence)
                                        })

                                st.session_state["waste_result"] = {
                                    "mode": "mixed",
                                    "detections": detections
                                }

                    except Exception as e:

                        st.error(f"Detection failed: {e}")

    except Exception as e:

        st.error(f"Unable to open this image: {e}")


# =====================================
# RESULTS DISPLAY
# =====================================

if "waste_result" in st.session_state:

    result_data = st.session_state["waste_result"]


    # =====================================
    # SINGLE WASTE RESULT
    # =====================================

    if (
        result_data["mode"] == "single"
        and mode == "Single Waste"
    ):

        st.write("")
        st.divider()

        st.markdown("## 🌱 Classification Result")

        with st.container(border=True):

            st.markdown("### ✅ Waste Successfully Identified")

            category = (
                result_data["category"]
                .replace("-", " ")
                .title()
            )

            confidence = result_data["confidence"]

            st.markdown(
                f"""
                <h1 style="
                    color:#315C3B;
                    font-size:38px;
                    margin-bottom:10px;
                ">
                    {category}
                </h1>
                """,
                unsafe_allow_html=True
            )

            st.markdown("**Prediction Confidence**")

            st.progress(
                min(max(confidence / 100, 0.0), 1.0)
            )

            st.caption(
                f"{confidence:.2f}% confidence"
            )


    # =====================================
    # MIXED WASTE RESULT
    # =====================================

    elif (
        result_data["mode"] == "mixed"
        and mode == "Mixed Waste"
    ):

        detections = result_data["detections"]

        st.write("")
        st.divider()

        st.markdown("## 🌱 Classification Result")

        with st.container(border=True):

            if detections:

                waste_types = list(dict.fromkeys(
                    item["category"]
                    .replace("-", " ")
                    .title()
                    for item in detections
                ))

                st.markdown(
                    f"### ♻️ Waste Detected: {', '.join(waste_types)}"
                )

                biodegradable = {
                    "biological",
                    "paper",
                    "cardboard"
                }

                non_biodegradable = {
                    "plastic",
                    "metal",
                    "battery",
                    "green-glass",
                    "brown-glass",
                    "white-glass"
                }

                bio_count = 0
                non_bio_count = 0

                for item in detections:

                    category = item["category"].lower()

                    if category in biodegradable:
                        bio_count += 1

                    elif category in non_biodegradable:
                        non_bio_count += 1

                if bio_count > 0 and non_bio_count == 0:

                    overall_type = "Biodegradable Waste"

                elif non_bio_count > 0 and bio_count == 0:

                    overall_type = "Non-Biodegradable Waste"

                elif bio_count > 0 and non_bio_count > 0:

                    overall_type = (
                        "Mixed Biodegradable and "
                        "Non-Biodegradable Waste"
                    )

                else:

                    overall_type = "Cannot Determine"

                st.markdown(
                    f"### 🌱 Overall Classification: {overall_type}"
                )

            else:

                st.warning(
                    "No waste objects were detected. Try another image."
                )


# =====================================
# FOOTER
# =====================================

st.write("")
st.divider()

st.markdown("### 🌿 EcoSort")

st.caption(
    "Smarter Waste Management. Greener Tomorrow."
)

st.caption(
    "AI-Powered Waste Classification Project"
)