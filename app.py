import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["OMP_NUM_THREADS"] = "1"
import sys
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

import streamlit as st
import cv2
import numpy as np
from src.preprocessing import preprocess_image
from src.detection import detect_plate
from src.extraction import extract_plate
from src.ocr import extract_text
from src.postprocess import clean_text
from src.utils import draw_bbox

st.set_page_config(page_title="ALPR System", page_icon="🚗", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }

.stApp { background-color: #0a0e1a; }

.header {
    text-align: center;
    padding: 48px 0 32px 0;
}
.header h1 {
    color: #ffffff;
    font-size: 2rem;
    font-weight: 700;
    letter-spacing: -0.5px;
    margin: 0;
}
.header p {
    color: #4a5568;
    font-size: 0.95rem;
    margin-top: 8px;
}

.upload-label {
    color: #4a5568;
    font-size: 0.8rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.img-caption {
    color: #4a5568;
    font-size: 0.75rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    text-align: center;
    margin-top: 8px;
}

.result-card {
    background: #021a0e;
    border: 2px solid #00ff88;
    border-radius: 12px;
    padding: 32px;
    text-align: center;
    margin-top: 24px;
    box-shadow: 0 0 24px rgba(0, 255, 136, 0.15);
}
.result-label {
    color: #00ff88;
    font-size: 0.7rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 16px;
}
.result-number {
    color: #00ff88;
    font-size: 2.8rem;
    font-weight: 700;
    letter-spacing: 8px;
    font-family: 'Courier New', monospace;
}
.result-sub {
    color: #2d6b4a;
    font-size: 0.75rem;
    margin-top: 12px;
    letter-spacing: 1px;
}

.warn-card {
    background: #0d1117;
    border: 1px solid #78350f;
    border-radius: 12px;
    padding: 24px;
    text-align: center;
    color: #f59e0b;
    font-size: 0.9rem;
    margin-top: 24px;
}

.err-card {
    background: #0d1117;
    border: 1px solid #7f1d1d;
    border-radius: 12px;
    padding: 24px;
    text-align: center;
    color: #ef4444;
    font-size: 0.9rem;
    margin-top: 24px;
}

.divider {
    border: none;
    border-top: 1px solid #1a1f2e;
    margin: 28px 0;
}

.stButton > button {
    background: #1d4ed8;
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 14px;
    font-size: 0.9rem;
    font-weight: 600;
    width: 100%;
    letter-spacing: 0.5px;
    transition: background 0.2s;
}
.stButton > button:hover {
    background: #2563eb;
}

.stFileUploader {
    background: #0d1117 !important;
    border: 1px dashed #1e3a5f !important;
    border-radius: 10px !important;
}

section[data-testid="stFileUploadDropzone"] {
    background: #0d1117;
    border: 1px dashed #1e3a5f;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="header">
    <h1>🚗 License Plate Recognition</h1>
    <p>Upload a vehicle image to detect and extract the number plate</p>
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader("", type=["jpg", "png", "jpeg"], label_visibility="collapsed")

if uploaded_file:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)

    if image is None:
        st.markdown('<div class="err-card">❌ Invalid image file</div>', unsafe_allow_html=True)
        st.stop()

    st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), width=500)
    st.markdown('<p class="img-caption">uploaded image</p>', unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    if st.button("Analyze Plate →"):
        with st.spinner(""):
            box = detect_plate(image)

        if box:
            image_with_box = draw_bbox(image.copy(), box)
            st.image(cv2.cvtColor(image_with_box, cv2.COLOR_BGR2RGB), width=700)
            st.markdown('<p class="img-caption">detected plate</p>', unsafe_allow_html=True)

            plate = extract_plate(image, box)

            if plate is None or plate.size == 0:
                st.markdown('<div class="err-card">❌ Plate extraction failed</div>', unsafe_allow_html=True)
                st.stop()

            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.image(cv2.cvtColor(plate, cv2.COLOR_BGR2RGB), width=300)
                st.markdown('<p class="img-caption">cropped plate</p>', unsafe_allow_html=True)

            with st.spinner(""):
                processed = plate
                text = extract_text(processed)
                final_text = clean_text(text)

            if final_text.strip() == "":
                st.markdown('<div class="warn-card">⚠️ Could not read plate text clearly</div>', unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">plate number detected</div>
                    <div class="result-number">{final_text}</div>
                    <div class="result-sub">Indian Vehicle Registration</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="err-card">❌ No plate detected in image</div>', unsafe_allow_html=True)