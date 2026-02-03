import streamlit as st
import requests

st.set_page_config(
    page_title="Healthcare Clinical Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥Healthcare Clinical Assistant (Non-Diagnostic)")

BACKEND_URL = "http://127.0.0.1:8000"

patients = []
try:
    res = requests.get(f"{BACKEND_URL}/patients")
    if res.status_code == 200:
        patients = res.json()
except:
    st.error("Backend not running. Start FastAPI first.")


st.sidebar.header("🧑‍⚕️ Patient Selection")

if patients:
    patient_display = [f"{p['patient_id']} - {p['name']}" for p in patients]
    selected = st.sidebar.selectbox("Select Patient", patient_display)

    selected_patient_id = selected.split(" - ")[0].strip()
    selected_patient_name = selected.split(" - ")[1].strip()

    tab_question, tab_answer, tab_debug = st.tabs(
        [" Ask Question", "Answer", "Debug"]
    )

    with tab_question:
        st.subheader(" Ask about the selected patient")
        question = st.text_input(
            "Enter your clinical question",
            placeholder="e.g. What medications were prescribed?"
        )

        ask_btn = st.button("Ask")


    with tab_answer:
        if ask_btn:
            if question.strip() == "":
                st.warning("Please enter a question.")
            else:
                final_question = f"{question} (Patient ID: {selected_patient_id})"

                response = requests.post(
                    f"{BACKEND_URL}/ask",
                    json={"question": final_question}
                )

                if response.status_code == 200:
                    data = response.json()
                    st.success("Answer generated successfully")
                    st.write(data["answer"])
                else:
                    st.error("Backend error. Check FastAPI logs.")

        else:
            st.info("Ask a question to see the answer here.")

    # ---------- Debug Tab ----------
    with tab_debug:
        if ask_btn and question.strip():
            if response.status_code == 200:
                st.subheader("SQL Query")
                st.code(data["sql_query"], language="sql")

                st.subheader("SQL Result")
                st.code(data["sql_result"])
        else:
            st.info("Debug details will appear after asking a question.")

else:
    st.info("No patients found in database. Run seed again.")
