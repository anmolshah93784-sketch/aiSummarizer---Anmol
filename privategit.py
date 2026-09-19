import streamlit as st

# GitHub icon aur top header menu ko chhupane ke liye CSS
hide_github_style = """
    <style>
    .viewerBadge_container__1QS13,     /* GitHub / Fork icon key liye */
    #MainMenu,                         /* Top right menu ke liye */
    header {visibility: hidden;}       /* Pure header bar ko hide karne ke liye */
    </style>
"""
st.markdown(hide_github_style, unsafe_allow_html=True)