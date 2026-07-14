import streamlit as st
import json
import random
import string
from pathlib import Path

DATABASE = "data.json"


# ------------------------
# Load Data
# ------------------------

def load_data():
    if Path(DATABASE).exists():
        try:
            with open(DATABASE, "r") as f:
                return json.load(f)
        except:
            return []
    return []


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


data = load_data()


# ------------------------
# Account Number Generator
# ------------------------

def generate_account():
    letters = random.choices(string.ascii_uppercase, k=3)
    digits = random.choices(string.digits, k=5)

    acc = letters + digits
    random.shuffle(acc)

    return "".join(acc)


# ------------------------
# Search User
# ------------------------

def search_user(acc, pin):
    for user in data:
        if user["Account Number"] == acc and user["PIN"] == pin:
            return user
    return None


# ------------------------
# Title
# ------------------------

st.set_page_config(page_title="Bank Management System", page_icon="🏦")

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Choose Option",
    (
        "Create Account",
        "Deposit",
        "Withdraw",
        "Show Details",
        "Update Details",
        "Delete Account",
    ),
)

# ===================================================
# CREATE ACCOUNT
# ===================================================

if menu == "Create Account":

    st.header("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    email = st.text_input("Email")
    pin = st.text_input("4 Digit PIN", type="password")

    if st.button("Create Account"):

        if len(pin) != 4 or not pin.isdigit():
            st.error("PIN must be exactly 4 digits.")

        elif age < 18:
            st.error("Age must be 18 or above.")

        else:

            account = generate_account()

            user = {
                "Name": name,
                "Age": age,
                "Email": email,
                "PIN": pin,
                "Account Number": account,
                "Balance": 0,
            }

            data.append(user)
            save_data(data)

            st.success("Account Created Successfully")

            st.info(f"Your Account Number : {account}")

# ===================================================
# DEPOSIT
# ===================================================

elif menu == "Deposit":

    st.header("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):

        user = search_user(acc, pin)

        if user:

            user["Balance"] += amount
            save_data(data)

            st.success("Money Deposited Successfully")

            st.write("Current Balance :", user["Balance"])

        else:
            st.error("Invalid Account Number or PIN")

# ===================================================
# WITHDRAW
# ===================================================

elif menu == "Withdraw":

    st.header("Withdraw Money")

    acc = st.text_input("Account Number")

    pin = st.text_input("PIN", type="password")

    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):

        user = search_user(acc, pin)

        if user:

            if amount > user["Balance"]:

                st.error("Insufficient Balance")

            else:

                user["Balance"] -= amount

                save_data(data)

                st.success("Money Withdrawn Successfully")

                st.write("Current Balance :", user["Balance"])

        else:

            st.error("Invalid Account Number or PIN")

# ===================================================
# SHOW DETAILS
# ===================================================

elif menu == "Show Details":

    st.header("Account Details")

    acc = st.text_input("Account Number")

    pin = st.text_input("PIN", type="password")

    if st.button("Show"):

        user = search_user(acc, pin)

        if user:

            st.json(user)

        else:

            st.error("User Not Found")

# ===================================================
# UPDATE
# ===================================================

elif menu == "Update Details":

    st.header("Update Account")

    acc = st.text_input("Account Number")

    pin = st.text_input("Current PIN", type="password")

    user = search_user(acc, pin)

    if user:

        name = st.text_input("New Name", user["Name"])

        email = st.text_input("New Email", user["Email"])

        newpin = st.text_input("New PIN", value=user["PIN"])

        if st.button("Update"):

            if len(newpin) != 4:

                st.error("PIN should be 4 digits")

            else:

                user["Name"] = name

                user["Email"] = email

                user["PIN"] = newpin

                save_data(data)

                st.success("Updated Successfully")

    elif acc != "" and pin != "":

        st.error("Invalid Details")

# ===================================================
# DELETE
# ===================================================

elif menu == "Delete Account":

    st.header("Delete Account")

    acc = st.text_input("Account Number")

    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):

        user = search_user(acc, pin)

        if user:

            data.remove(user)

            save_data(data)

            st.success("Account Deleted Successfully")

        else:

            st.error("Invalid Details")