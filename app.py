import hmac
import os

import streamlit as st
import subprocess
import sys
from pathlib import Path


@st.cache_resource(show_spinner="Preparing documents...")
def build_index():
    if not Path("chroma_db").exists():
        subprocess.run([sys.executable, "ingest.py"], check=True)


build_index()

from rag import ACCESS, ask

st.set_page_config(page_title="College Knowledge Assistant", layout="centered")
st.title("College Knowledge Assistant")

# Login
if "role" not in st.session_state:
    role = st.selectbox("Role", list(ACCESS))
    password = st.text_input("Password", type="password")
    if st.button("Log in"):
        correct = os.getenv(f"{role.upper()}_PASSWORD", "")
        if correct and hmac.compare_digest(password.encode(), correct.encode()):
            st.session_state.role = role
            st.session_state.history = []
            st.rerun()
        else:
            st.error("Wrong password.")
    st.stop()

role = st.session_state.role
st.sidebar.write(f"Logged in as **{role}**")
if st.sidebar.button("Log out"):
    st.session_state.clear()  # the next user must not see this chat
    st.rerun()


def show(item):
    st.chat_message("user").write(item["question"])
    with st.chat_message("assistant"):
        st.write(item["answer"])
        with st.expander("Sources searched"):
            for source in item["sources"]:
                st.text(source)


if not st.session_state.history:
    st.info("Ask a question about your college documents.")
for item in st.session_state.history:
    show(item)

question = st.chat_input("Your question")
if question:
    try:
        with st.spinner("Searching documents..."):
            answer, sources = ask(question, role)
    except Exception as error:
        print(error)  # details stay in the terminal
        st.error("Could not get an answer. Please try again.")
    else:
        item = {"question": question, "answer": answer, "sources": sources}
        st.session_state.history.append(item)
        show(item)