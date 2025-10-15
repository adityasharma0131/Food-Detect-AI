import streamlit as st
import requests
from datetime import datetime

# -------------------------------
# 🌟 Page Configuration
# -------------------------------
st.set_page_config(
    page_title="🍔 Food Detection & Nutrition Insights",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------------------
# 🎨 Custom Modern Styling
# -------------------------------
st.markdown(
    """
    <style>
    /* Background Gradient */
    .stApp {
        background: linear-gradient(135deg, #fff8e1 0%, #fffde7 100%);
        font-family: 'Poppins', sans-serif;
    }

    /* Header Animation */
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Hero Section */
    .hero-container {
        text-align: center;
        margin-top: 1em;
        animation: fadeInDown 0.8s ease-out;
    }

    .hero-title {
        color: #e65100;
        font-size: 2.6em;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin-bottom: 0.2em;
        text-shadow: 0 2px 10px rgba(255, 183, 77, 0.4);
    }

    .hero-subtext {
        color: #5d4037;
        font-size: 1.1em;
        margin-bottom: 1em;
    }

    /* Result Card */
    .result-card {
        background: #ffffffcc;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        backdrop-filter: blur(10px);
        margin-top: 1.8em;
        transition: all 0.3s ease;
    }
    .result-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 40px rgba(255, 152, 0, 0.2);
    }

    .food-title {
        color: #d84315;
        font-size: 2em;
        font-weight: 700;
        margin-bottom: 0.5em;
        letter-spacing: 0.5px;
    }

    .info-badge {
        display: inline-block;
        background: linear-gradient(90deg, #ffe0b2, #ffcc80);
        color: #e65100;
        border-radius: 10px;
        padding: 0.35em 0.9em;
        font-size: 0.95em;
        margin: 0.2em 0.3em 0.4em 0;
        font-weight: 600;
        letter-spacing: 0.2px;
    }

    .section-title {
        color: #ef6c00;
        font-size: 1.25em;
        font-weight: 600;
        margin-top: 1.3em;
        margin-bottom: 0.5em;
    }

    .details-list {
        margin-left: 1em;
        line-height: 1.8;
        color: #4e342e;
    }

    .timestamp {
        color: #795548;
        font-size: 0.9em;
        text-align: right;
        margin-top: 1.2em;
    }

    /* Button Style */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #ff7043, #ffb74d);
        color: white;
        font-weight: 600;
        border-radius: 12px;
        padding: 0.6em 1.2em;
        transition: 0.3s;
        border: none;
    }
    div.stButton > button:first-child:hover {
        transform: scale(1.03);
        box-shadow: 0 4px 15px rgba(255, 152, 0, 0.4);
    }

    /* Upload Widget */
    section[data-testid="stFileUploader"] {
        border: 2px dashed #ffcc80;
        border-radius: 16px;
        padding: 1em;
        background-color: #fffde7cc;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------------
# 🧁 Header Section
# -------------------------------
st.markdown(
    """
    <div class='hero-container'>
        <div style='font-size:3em;'>🍱</div>
        <div class='hero-title'>AI Food Detection & Nutrition Insights</div>
        <div class='hero-subtext'>
            Upload a food image to identify what it is, estimate calories, and explore key nutrients 🍎🥗
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Backend API URL
api_url = "http://127.0.0.1:8000"

# -------------------------------
# 📸 Upload Section
# -------------------------------
col1, col2 = st.columns([1, 2])

with col1:
    uploaded_file = st.file_uploader(
        "📤 Upload a Food Image", type=["jpg", "jpeg", "png"]
    )
    if uploaded_file is not None:
        st.image(uploaded_file, caption="🍽️ Your Food Image", use_container_width=True)

with col2:
    if uploaded_file is not None:
        if st.button("🔍 Analyze Food", use_container_width=True):
            with st.spinner("Detecting food and analyzing nutrients... 🍳"):
                try:
                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type,
                        )
                    }
                    response = requests.post(f"{api_url}/food-detection-file", files=files)

                    if response.status_code == 200:
                        result = response.json()

                        # ⚠️ Invalid Image
                        if result.get("food_type") == "invalid_image":
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown("<div class='food-title'>⚠️ Invalid Image</div>", unsafe_allow_html=True)
                            st.markdown("<p style='color:#e64a19;font-size:1.1em;'>Please upload a clear food image for accurate detection.</p>", unsafe_allow_html=True)
                            st.markdown("</div>", unsafe_allow_html=True)

                        # 🍔 Food Detected
                        elif result.get("food_detected"):
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown(f"<div class='food-title'>🍔 {result.get('food_name', 'Unknown Food')}</div>", unsafe_allow_html=True)
                            st.markdown(
                                f"<span class='info-badge'>Type: {result.get('food_type', 'N/A')}</span>"
                                f"<span class='info-badge'>Calories: {result.get('calories', 'N/A')}</span>"
                                f"<span class='info-badge'>Confidence: {result.get('confidence', 'N/A')}%</span>",
                                unsafe_allow_html=True,
                            )

                            # Ingredients
                            st.markdown("<div class='section-title'>🧂 Ingredients</div>", unsafe_allow_html=True)
                            st.markdown("<ul class='details-list'>", unsafe_allow_html=True)
                            for ingredient in result.get("ingredients", []):
                                st.markdown(f"<li>{ingredient}</li>", unsafe_allow_html=True)
                            st.markdown("</ul>", unsafe_allow_html=True)

                            # Nutritional Info
                            st.markdown("<div class='section-title'>🥗 Nutritional Information</div>", unsafe_allow_html=True)
                            st.markdown("<ul class='details-list'>", unsafe_allow_html=True)
                            for nutrient in result.get("nutritional_info", []):
                                st.markdown(f"<li>{nutrient}</li>", unsafe_allow_html=True)
                            st.markdown("</ul>", unsafe_allow_html=True)

                            # Health Insights
                            if result.get("health_insights"):
                                st.markdown("<div class='section-title'>💡 Health Insights</div>", unsafe_allow_html=True)
                                st.markdown("<ul class='details-list'>", unsafe_allow_html=True)
                                for insight in result.get("health_insights", []):
                                    st.markdown(f"<li>{insight}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)

                            # Dietary Warnings
                            if result.get("dietary_warnings"):
                                st.markdown("<div class='section-title'>⚠️ Dietary Warnings</div>", unsafe_allow_html=True)
                                st.markdown("<ul class='details-list'>", unsafe_allow_html=True)
                                for warning in result.get("dietary_warnings", []):
                                    st.markdown(f"<li>{warning}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)

                            st.markdown(
                                f"<div class='timestamp'>🕒 {result.get('analysis_timestamp', datetime.now().isoformat())}</div>",
                                unsafe_allow_html=True,
                            )
                            st.markdown("</div>", unsafe_allow_html=True)

                        # ❓ Unknown Image
                        else:
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown("<div class='food-title'>❓ Could Not Identify Food</div>", unsafe_allow_html=True)
                            st.markdown("<p style='color:#ff5722;font-size:1.1em;'>Try another image or better lighting for clarity.</p>", unsafe_allow_html=True)
                            st.markdown("</div>", unsafe_allow_html=True)

                    else:
                        st.error(f"API Error: {response.status_code}")
                        st.write(response.text)

                except Exception as e:
                    st.error(f"Error: {str(e)}")
