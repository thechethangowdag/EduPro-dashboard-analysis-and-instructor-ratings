import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    xl = pd.read_excel("EduPro_Online_Platform.xlsx", sheet_name=None)
    teachers = xl["Teachers"]
    courses = xl["Courses"]
    transactions = xl["Transactions"]
    users = xl["Users"]

    enroll = transactions.groupby("TeacherID").size().reset_index(name="Enrollments")
    teachers = teachers.merge(enroll, on="TeacherID", how="left")
    teachers["Enrollments"] = teachers["Enrollments"].fillna(0).astype(int)

    def tier(r):
        if r >= 3.5:   return "High"
        elif r >= 2.0: return "Mid"
        return "Low"

    teachers["RatingTier"] = teachers["TeacherRating"].apply(tier)
    bins   = [0, 3, 6, 9, 12, 30]
    labels = ["1–3 yrs", "4–6 yrs", "7–9 yrs", "10–12 yrs", "13+ yrs"]
    teachers["ExpBin"] = pd.cut(teachers["YearsOfExperience"], bins=bins, labels=labels)

    master = (
        transactions
        .merge(courses, on="CourseID", how="left")
        .merge(teachers, on="TeacherID", how="left", suffixes=("_course", "_teacher"))
    )
    return teachers, courses, transactions, users, master
