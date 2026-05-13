import streamlit as st
import google.generativeai as genai
import easyocr
from PIL import Image
import numpy as np

# --- UI SETUP ---
st.set_page_config(page_title="Health Scanner AI", page_icon="🥗")
st.title("🥗 Health Scanner AI")
st.write("Take a photo of the ingredients list to see if it's healthy!")

# --- API CONFIG ---
# You can enter your key directly in the app sidebar
with st.sidebar:
    api_key = st.text_input("Enter Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    reader = easyocr.Reader(['en'])

    # --- IMAGE UPLOAD ---
    img_file = st.camera_input("Take a photo of the label") # This opens the mobile camera!

    if img_file:
        # Convert upload to image
        img = Image.open(img_file)
        st.image(img, caption="Scanning...")

        # 1. OCR Process
        with st.spinner("Reading ingredients..."):
            img_array = np.array(img)
            results = reader.readtext(img_array)
            text = " ".join([res[1] for res in results])
            st.info(f"Extracted Text: {text}")

        # 2. AI Analysis
        with st.spinner("Consulting Nutritionist AI..."):
            prompt = f"Analyze these ingredients: {text}. Return: Verdict (Healthy/Unhealthy), Score (/10), and 1 sentence reason."
            response = model.generate_content(prompt)
            
            st.subheader("Final Verdict")
            st.success(response.text)
else:
    st.warning("Please enter your Gemini API Key in the sidebar to start.")
