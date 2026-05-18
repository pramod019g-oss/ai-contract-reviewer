import streamlit as st
from dotenv import load_dotenv
from reviewer import review_contract

load_dotenv()

st.set_page_config(page_title="AI Contract Reviewer", page_icon="📜", layout="wide")
st.title("📜 AI Contract Reviewer")
st.caption("Upload a contract and get instant AI-powered review with risk analysis")

uploaded_file = st.file_uploader("Upload your contract (PDF or TXT)", type=["pdf", "txt"])

col1, col2 = st.columns([2, 1])
with col2:
    focus = st.selectbox("Review Focus", [
        "Full Review",
        "Risk Analysis",
        "Key Clauses",
        "Payment Terms",
        "Termination Clauses",
        "Liability & Indemnity"
    ])

if uploaded_file and st.button("🔍 Review Contract", use_container_width=True):
    with st.spinner("Analyzing contract..."):
        result = review_contract(uploaded_file, focus)

    st.markdown("---")

    # Risk Score
    col1, col2, col3 = st.columns(3)
    col1.metric("Risk Level", result["risk_level"], help="Overall contract risk")
    col2.metric("Clauses Found", result["clause_count"])
    col3.metric("Red Flags", result["red_flags"])

    st.markdown("---")

    # Summary
    st.subheader("📋 Summary")
    st.markdown(result["summary"])

    # Key Findings
    st.subheader("🔑 Key Findings")
    for finding in result["findings"]:
        icon = "🔴" if finding["severity"] == "High" else "🟡" if finding["severity"] == "Medium" else "🟢"
        with st.expander(f"{icon} {finding['title']} — {finding['severity']} Risk"):
            st.markdown(finding["detail"])

    # Recommendations
    st.subheader("💡 Recommendations")
    st.markdown(result["recommendations"])

    # Full Analysis
    with st.expander("📄 Full Contract Analysis"):
        st.markdown(result["full_analysis"])
