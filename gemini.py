# basic_chatbot.py

import streamlit as st
import google.generativeai as genai
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


st.set_page_config(page_title="Gemini Chatbot")
st.title(" Simple Gemini Chatbot")

user_input = st.text_input("ask thing:")
uploaded_image = st.file_uploader("Image", type=["jpg", "jpeg", "png"])
if st.button("Send"):
    inputs = []

    if uploaded_image:
        image = Image.open(uploaded_image)
        st.image(image, caption="Your uploaded image", use_column_width=True)
        inputs.append(image) 

    if user_input:
        inputs.append(user_input)

    if inputs:
        st.write("thinking")  
        response = model.generate_content(inputs) 
        st.subheader("Answer")

        st.write(response.text) 
