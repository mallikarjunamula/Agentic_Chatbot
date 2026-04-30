import os
import streamlit as st
from langchain_openai import ChatOpenAI

class OpenaiLLM:
    def __init__(self,user_contols_input):
        self.user_controls_input=user_contols_input

    def get_llm_model(self):
        try:
            groq_api_key=self.user_controls_input["OPENAI_API_KEY"]
            selected_groq_model=self.user_controls_input["selected_openai_model"]
            if groq_api_key=='' and os.environ["OPENAI_API_KEY"] =='':
                st.error("Please Enter the OpenAI API KEY")

            llm=ChatOpenAI(api_key=groq_api_key,model=selected_groq_model)

        except Exception as e:
            raise ValueError(f"Error Ocuured With Exception : {e}")
        return llm