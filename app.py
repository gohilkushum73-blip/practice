import  streamlit as st
st.title("FITTRAK")
st.write("welcome to FITTRAK, your personal fitness tracking app")

import streamlit as st
import sqlite3
import datetime

# ---------------- DATABASE CONNECTION ----------------
def con():
    c = sqlite3.connect('fittrak.db', check_same_thread=False)
    cr = c.cursor()

    cr.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            gender TEXT
        )
    """)

    cr.execute("""
        CREATE TABLE IF NOT EXISTS workouts(
            wid INTEGER PRIMARY KEY AUTOINCREMENT,
            userid INTEGER,
            date TEXT,
            exercise TEXT,
            duration INTEGER,
            calories_burned INTEGER,
            FOREIGN KEY(userid) REFERENCES users(id)
        )
    """)

    c.commit()
    return c

conn = con()
cur = conn.cursor()

# ---------------- STREAMLIT UI ----------------
st.title("🏋️ FitTRAK - Fitness Tracker App")

menu = st.sidebar.selectbox(
    "Menu",
    ["Register User", "Log Exercise", "View Exercise Progress", "View All Users"]
)

# ---------------- REGISTER USER ----------------
if menu == "Register User":
    st.header("🧑 Register New User")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    if st.button("Register"):
        cur.execute(
            "INSERT INTO users (name, age, gender) VALUES (?, ?, ?)",
            (name, age, gender)
        )
        conn.commit()
        st.success(f"User registered successfully! User ID: {cur.lastrowid}")

# ---------------- LOG EXERCISE ----------------
elif menu == "Log Exercise":
    st.header("🏃 Log Exercise")

    uid = st.number_input("User ID", min_value=1)
    exercise = st.text_input("Exercise Name")
    duration = st.number_input("Duration (minutes)", min_value=1)
    calories = st.number_input("Calories Burned", min_value=1)

    if st.button("Log Exercise"):
        date = datetime.date.today().strftime('%Y-%m-%d')

        cur.execute("""
            INSERT INTO workouts (userid, date, exercise, duration, calories_burned)
            VALUES (?, ?, ?, ?, ?)
        """, (uid, date, exercise, duration, calories))

        conn.commit()
        st.success("Exercise logged successfully!")

# ---------------- VIEW EXERCISE PROGRESS ----------------
elif menu == "View Exercise Progress":
    st.header("📊 Exercise Progress")

    uid = st.number_input("Enter User ID", min_value=1)

    if st.button("View Progress"):
        cur.execute("""
            SELECT date, exercise, duration, calories_burned
            FROM workouts
            WHERE userid = ?
        """, (uid,))
        rows = cur.fetchall()

        if rows:
            st.table(rows)
        else:
            st.warning("No workout records found.")

# ---------------- VIEW ALL USERS ----------------
elif menu == "View All Users":
    st.header("👥 All Registered Users")

    cur.execute("SELECT * FROM users")
    rows = cur.fetcha

