import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Face Emotion Detection",
    page_icon="😊",
    layout="wide"
)

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Option",
    [
        "🏠 Home",
        "📷 Live Camera",
        "🖼️ Upload Image",
        "ℹ️ About"
    ]
)

# Home Page
if page == "🏠 Home":
    st.title("😊 AI Face Emotion Detection")

    st.write("""
    Welcome to the AI Face Emotion Detection System.

    ### Features
    - 😊 Detect 7 emotions
    - 📷 Live webcam detection
    - 🖼️ Image upload detection
    - 🤖 PyTorch CNN model
    - 💻 Works completely offline
    """)

# Camera Page
elif page == "📷 Live Camera":
    st.header("📷 Live Camera")
    st.info("Live camera will be added in the next step.")

# Image Page
elif page == "🖼️ Upload Image":
    st.header("🖼️ Upload Image")
    st.info("Image upload emotion detection will be added in the next step.")

# About Page
elif page == "ℹ️ About":
    st.header("About Project")

    st.write("""
    **AI Face Emotion Detection**

    Technologies Used:
    - Python
    - PyTorch
    - OpenCV
    - Streamlit
    - FER2013 Dataset
    """)