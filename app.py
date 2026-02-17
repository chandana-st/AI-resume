import streamlit as st
import requests
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

st.set_page_config(layout="wide")
st.title("🚀 AI Resume Navigator V2")

uploaded_file = st.file_uploader("Upload Resume", type=["txt","pdf","docx"])

roles = [
    "Data Scientist",
    "Software Developer",
    "DevOps Engineer",
    "Business Analyst",
    "Digital Marketing"
]

selected_role = st.selectbox("Select Role", roles)

if st.button("Analyze Resume"):

    files = {"file": uploaded_file}
    data = {"role": selected_role}

    response = requests.post(
        "http://127.0.0.1:5000/analyze",
        files=files,
        data=data
    )

    if response.status_code == 200:
        st.session_state.result = response.json()

if "result" in st.session_state:

    result = st.session_state.result

    # ===============================
    # SCORES
    # ===============================

    col1, col2 = st.columns(2)
    col1.metric("Resume Score", f'{result["resume_score"]}%')
    col2.metric("ATS Score", f'{result["ats_score"]}%')

    # ===============================
    # VISUALIZATION
    # ===============================

    fig = plt.figure()
    plt.bar(["Matched","Missing"],
            [len(result["matched_skills"]),
             len(result["missing_skills"])])
    st.pyplot(fig)

    # ===============================
    # SKILL GAP
    # ===============================

    st.subheader("Matched Skills")
    st.write(result["matched_skills"])

    st.subheader("Missing Skills")
    st.write(result["missing_skills"])

    # ===============================
    # ROADMAP
    # ===============================

    st.subheader("30-Day Structured Roadmap")

    progress = st.slider("Track Progress (%)",0,100,0)

    for day, content in result["roadmap"].items():
        st.markdown(f"**{day}** — [{content['title']}]({content['link']})")
        st.caption(content["description"])

    # ===============================
    # PROJECTS
    # ===============================

    st.subheader("Suggested Projects")
    for p in result["projects"]:
        st.write("•", p)

    # ===============================
    # AI FEEDBACK
    # ===============================

    st.subheader("AI Resume Feedback")
    st.write(result["feedback"])

    # ===============================
    # PDF REPORT
    # ===============================

    if st.button("Download PDF Report"):

        pdf_path = "resume_report.pdf"
        doc = SimpleDocTemplate(pdf_path)
        elements = []
        styles = getSampleStyleSheet()

        elements.append(Paragraph("AI Resume Analysis Report", styles["Heading1"]))
        elements.append(Spacer(1,0.3*inch))

        elements.append(Paragraph(f"Resume Score: {result['resume_score']}%", styles["Normal"]))
        elements.append(Paragraph(f"ATS Score: {result['ats_score']}%", styles["Normal"]))

        doc.build(elements)

        with open(pdf_path, "rb") as f:
            st.download_button("Click to Download",
                               f,
                               file_name="AI_Resume_Report.pdf")
