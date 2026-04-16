import streamlit as st

# Dummy users
USERS = {
    "admin": "1234",
    "ayush": "password"
}

def login():
    st.sidebar.subheader("🔐 Login")

    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if st.sidebar.button("Login"):
        if username in USERS and USERS[username] == password:
            st.session_state["logged_in"] = True
            st.session_state["user"] = username
        else:
            st.sidebar.error("Invalid Credentials")

def logout():
    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False