import streamlit as st
from google import genai
from google.genai import types
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.genreate_contennt(model="gemin-2.0-flash", contents=contents)
        return response.text
    
    except Exception as e:
        return f"Error : {e}"

def setup_ui():
    st.title("Ai teaching Assistant")
    st.write("Welcome! you can ask me anything about various subjects and i'll provide infomation about the subject")
    user_input=st.text_input("enter your question here: ")
    if user_input:
        st.write(f"your question: {user_input}")
        response=generate_response(user_input)
        st.write(f"Ai answer:{response}")
    else:
        st.write("please enter a question")

def main():
    setup_ui()

if __name__=="__main__":
    main()




    


