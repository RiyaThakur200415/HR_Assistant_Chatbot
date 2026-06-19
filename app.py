import streamlit as st

from hr_agent import (
    ask_agent,
    eligibility_checker,
    experience_calculator,
    interview_question
)

st.set_page_config(
    page_title="HR Recruitment Assistant",
    layout="wide"
)

st.title("🤖 HR Recruitment AI Assistant")

menu = st.sidebar.selectbox(
    "Choose Tool",
    [
        "Chat Assistant",
        "Eligibility Checker",
        "Experience Calculator",
        "Interview Questions"
    ]
)

# --------------------------------------------------
# CHAT
# --------------------------------------------------

if menu == "Chat Assistant":

    st.subheader("Company Policy Chat")

    query = st.text_input(
        "Ask a question"
    )

    if st.button("Ask"):

        with st.spinner("Thinking..."):

            answer = ask_agent(query)

        st.success(answer)

# --------------------------------------------------
# ELIGIBILITY
# --------------------------------------------------

elif menu == "Eligibility Checker":

    st.subheader("Eligibility Checker")

    skills = st.text_area(
        "Enter Skills",
        placeholder="Python, SQL, Git"
    )

    if st.button("Check Eligibility"):

        result = eligibility_checker.invoke(
            {"skills": skills}
        )

        st.info(result)

# --------------------------------------------------
# EXPERIENCE
# --------------------------------------------------

elif menu == "Experience Calculator":

    st.subheader("Experience Calculator")

    year = st.number_input(
        "Start Year",
        min_value=2000,
        max_value=2030,
        value=2022
    )

    if st.button("Calculate"):

        result = experience_calculator.invoke(
            {"start_year": int(year)}
        )

        st.success(result)

# --------------------------------------------------
# INTERVIEW QUESTIONS
# --------------------------------------------------

elif menu == "Interview Questions":

    st.subheader("Generate Interview Questions")

    skills = st.text_input(
        "Enter Skills"
    )

    if st.button("Generate"):

        questions = interview_question.invoke(
            {"skills": skills}
        )

        st.write(questions)