import streamlit as st



from validation import valid_username, strong_password
from auth import *



if "logged_in" not in st.session_state:
    st.session_state.logged_in=False

if "username" not in st.session_state:
    st.session_state.username=""

menu=["Signup","Login"]

if st.session_state.logged_in:
    menu=["Welcome"]

choice=st.sidebar.selectbox("Menu",menu)

# ---------------- SIGNUP ---------------- #

if choice=="Signup":

    st.title("Signup")

    username=st.text_input("Username")

    password=st.text_input("Password",type="password")

    confirm=st.text_input("Retype Password",type="password")

    if st.button("Register"):

        ok,msg=valid_username(username)

        if not ok:
            st.warning(msg)

        elif username_exists(username):
            st.warning("Username already exists.")

        else:

            ok,msg=strong_password(password)

            if not ok:
                st.warning(msg)

            elif password!=confirm:
                st.warning("Passwords do not match.")

            else:
                signup(username,password)
                st.success("Registration Successful!")

# ---------------- LOGIN ---------------- #

elif choice=="Login":

    st.title("Login")

    username=st.text_input("Username")

    password=st.text_input("Password",type="password")

    if st.button("Login"):

        result=login(username,password)

        if result=="no_user":
            st.error("Username does not exist")

        elif result=="wrong_password":
            st.error("Incorrect password")

        else:
            st.session_state.logged_in=True
            st.session_state.username=username
            st.rerun()

# ---------------- WELCOME ---------------- #

if st.session_state.logged_in:

    st.title("Welcome")

    st.success(f"Welcome {st.session_state.username}")

    option=st.radio(
        "Choose Option",
        ["Update Account","Delete Account"]
    )

    # -------- Update -------- #

    if option=="Update Account":

        new_username=st.text_input("New Username")

        new_password=st.text_input(
            "New Password",
            type="password"
        )

        if st.button("Update"):

            ok,msg=valid_username(new_username)

            if not ok:
                st.warning(msg)

            elif username_exists(new_username) and new_username!=st.session_state.username:
                st.warning("Username already exists.")

            else:

                ok,msg=strong_password(new_password)

                if not ok:
                    st.warning(msg)

                else:

                    update_account(
                        st.session_state.username,
                        new_username,
                        new_password
                    )

                    st.session_state.username=new_username

                    st.success("Account Updated Successfully")

    # -------- Delete -------- #

    if option=="Delete Account":

        confirm=st.checkbox("I confirm to delete my account")

        if confirm:

            if st.button("Delete Account"):

                delete_account(st.session_state.username)

                st.success("Account Deleted")

                st.session_state.logged_in=False
                st.session_state.username=""

                st.rerun()
