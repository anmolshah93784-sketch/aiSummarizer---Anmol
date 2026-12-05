from openai import OpenAI
import streamlit as st

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=st.secrets["gsk_api"]
)

def summarize_notes(My_notes):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a helpfull assistant that summarizes the given notes clearly and concisely.Also,at last,provide exam related questions & answers or solve numericals if asked."},
            {"role":"user","content":f"Summarize these notes:\n\n{My_notes}"}
        ],
        temperature=0.5,
        max_tokens=500
    )
    return response.choices[0].message.content
