### Health Management APP

from dotenv import load_dotenv
load_dotenv()  # load all the environment variables
import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to load Google Gemini Pro Vision API and get response
def get_gemini_response(input_prompt, image_data, user_input):
    model = genai.GenerativeModel(model_name="gemini-2.5-pro")
    response = model.generate_content([input_prompt, image_data, user_input])


    return response.text

def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        image_parts = {
            "mime_type": uploaded_file.type,
            "data": bytes_data
        }
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")

# Streamlit app initialization
input_prompt = """
You are an expert nutritionist. Analyze the food items in the image,
calculate the total calories, and provide details for each item in the following format:
1. Item 1 - number of calories
2. Item 2 - number of calories
----
----
"""
st.set_page_config(page_title="AI Nutritionist App")

st.header("AI Nutritionist App")
user_input = st.text_input("Input Prompt: ", key="input")
uploaded_file = st.file_uploader("Choose an image ...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_column_width=True)

if st.button("Tell me the total calories"):
    if uploaded_file is not None:
        image_data = input_image_setup(uploaded_file)
        response = get_gemini_response(input_prompt, image_data, user_input)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.warning("Please upload an image before submitting.")
