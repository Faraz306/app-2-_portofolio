import pandas
import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

col1, col2 = st.columns(2)

with col1:
    st.image("WIN_20251120_20_10_28_Pro.jpg")

with col2:
    st.title("Yamaan Faraz 'From INDIA'")
    content = """
    I was born on 2016/2/13 then i started school at 2021 between the 5 Years before school, I played on my phone and watch TV for almost
    24 Hours. After i turned 4, my Mom beated me because i couldn't learn ABCD . Finally when i turned 5 Years old, i learned ABCD.
    and then my Dad came from USA to INDIA. I was soo happy to see my Dad and he brought lots of choclate. that's when my proggraming story
    started. My dad introduced me to JS. That language didn't fit my learning. then my Dad introduced me to scratch. it was the worst 
    proggraming language. And then, finally, My Dad Introduced me to Python. It sure is slow but soo cool and easy. And now , I am 9 Years old.
    I am very proud of my Dad and Mom. and now on 2026/2/13, I will be 10 years old.
    """
    st.info(content)
content_2 = """
<b>Below you can find some of my apps. Feel free to contact me!</b>
"""

st.write(content_2, unsafe_allow_html=True)

col3, empty_col,col4 = st.columns([1.5, 0.5, 1.5])

import csv
df = pd.read_csv("data.csv", delimiter=";")
with col3:
    for index, row in df[:10].iterrows():
        st.title(row["title"])
        st.write(row["description"])
        st.markdown(f"[Source code]({row['url']})")
        st.image(row["image"])

with col4:
    for index, row in df[10:].iterrows():
        st.title(row["title"])
        st.write(row["description"])
        st.markdown(f"[Source code]({row['url']})")
        st.image(row["image"])