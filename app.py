import streamlit as st
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("Email Summarizer AI")

email_text = st.text_area("Paste your email here:")

if st.button("Summarize"):
    if email_text.strip():
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "Summarize emails clearly."},
                {"role": "user", "content": email_text}
            ]
        )
        summary = response.choices[0].message["content"]
        st.subheader("Summary:")
        st.write(summary)
