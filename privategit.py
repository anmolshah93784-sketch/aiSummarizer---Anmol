import streamlit as st

# GitHub icon, Deploy button aur MainMenu ko completely hide karne ke liye CSS
hide_elements_style = """
    <style>
    #MainMenu {visibility: hidden;}       /* Top right ka hamburger menu hide karne ke liye */
    header {visibility: hidden;}         /* Pura top header section hide karne ke liye */
    footer {visibility: hidden;}         /* Bottom me 'Made with Streamlit' hide karne ke liye */
    
    #GithubIcon {visibility: hidden;}     /* Dedicated GitHub Icon ko hide karne ke liye */
    .stDeployButton {display: none;}     /* Deploy button ko permanently hatane ke liye */
    
    /* Agar fir bhi toolbar ya icons dikhein, to ye naye version ke test-ids ko block karega */
    div[data-testid="stToolbar"] {visibility: hidden;} 
    div[data-testid="stDecoration"] {display: none;}
    </style>
"""

# Is markdown line se CSS apply ho jayegi
st.markdown(hide_elements_style, unsafe_allow_html=True)

# Aapki website ka baaki code iske niche aayega
st.title("Welcome to My Website")
st.write("Ab aapko top par koi bhi Git ya menu option nahi dikhega.")
