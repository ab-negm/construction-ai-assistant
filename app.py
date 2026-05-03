import streamlit as st
from utils.analyzer import analyze_document
from utils.risk import assess_risk
from utils.safety import generate_safety_checklist
from utils.chat import construction_chat

st.set_page_config(
    page_title="ConstructAI Assistant",
    page_icon="🏗️",
    layout="wide"
)

st.markdown("""
    <style>
    .main-title { font-size: 2.2rem; font-weight: 700; color: #1a1a2e; }
    .subtitle { font-size: 1rem; color: #555; margin-bottom: 2rem; }
    .feature-card {
        background: #f8f9fa;
        border-left: 4px solid #e67e22;
        padding: 1rem 1.2rem;
        border-radius: 4px;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🏗️ ConstructAI Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-powered toolkit for construction project management</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Document Analyzer",
    "⚠️ Risk Assessor",
    "🦺 Safety Checklist",
    "💬 Project Chat"
])

# ── Tab 1: Document Analyzer ──────────────────────────────────────────────────
with tab1:
    st.header("Contract & Document Analyzer")
    st.write("Paste a construction contract, scope of work, or any project document below. The AI will extract key obligations, deadlines, risks, and action items.")

    doc_text = st.text_area(
        "Paste document text here",
        height=250,
        placeholder="e.g. This agreement is entered into on 1st May 2026 between XYZ Contractors Ltd..."
    )

    if st.button("Analyze Document", type="primary", key="analyze_btn"):
        if not doc_text.strip():
            st.warning("Please paste some document text first.")
        else:
            with st.spinner("Analyzing document..."):
                result = analyze_document(doc_text)
            st.markdown("### Analysis Results")
            st.markdown(result)

# ── Tab 2: Risk Assessor ──────────────────────────────────────────────────────
with tab2:
    st.header("Project Risk Assessor")
    st.write("Describe your project and the AI will identify key risks, rate their severity, and suggest mitigations.")

    col1, col2 = st.columns(2)
    with col1:
        project_type = st.selectbox("Project Type", [
            "Residential Build", "Commercial Construction",
            "Infrastructure / Civil", "Renovation / Refurbishment",
            "Industrial Facility", "Other"
        ])
        location = st.text_input("Project Location", placeholder="e.g. Cairo, Egypt")

    with col2:
        budget = st.text_input("Estimated Budget", placeholder="e.g. $2,000,000")
        duration = st.text_input("Project Duration", placeholder="e.g. 18 months")

    project_description = st.text_area(
        "Project Description",
        height=150,
        placeholder="Briefly describe the scope of work, site conditions, key stakeholders..."
    )

    if st.button("Assess Risks", type="primary", key="risk_btn"):
        if not project_description.strip():
            st.warning("Please provide a project description.")
        else:
            with st.spinner("Assessing project risks..."):
                result = assess_risk(
                    project_type, location, budget, duration, project_description
                )
            st.markdown("### Risk Assessment Report")
            st.markdown(result)

# ── Tab 3: Safety Checklist ───────────────────────────────────────────────────
with tab3:
    st.header("Safety Checklist Generator")
    st.write("Generate a customized site safety checklist tailored to your project type and activities.")

    col1, col2 = st.columns(2)
    with col1:
        work_type = st.multiselect("Work Activities", [
            "Excavation & Earthworks", "Structural Steel Erection",
            "Concrete Pouring", "Scaffolding", "Electrical Installation",
            "Roofing", "Demolition", "Working at Height",
            "Heavy Machinery Operation", "Confined Space Work"
        ])
    with col2:
        workers = st.number_input("Number of Workers on Site", min_value=1, max_value=10000, value=20)
        site_notes = st.text_input("Special Site Conditions", placeholder="e.g. near live railway, high groundwater...")

    if st.button("Generate Checklist", type="primary", key="safety_btn"):
        if not work_type:
            st.warning("Please select at least one work activity.")
        else:
            with st.spinner("Generating safety checklist..."):
                result = generate_safety_checklist(work_type, workers, site_notes)
            st.markdown("### Safety Checklist")
            st.markdown(result)

            st.download_button(
                label="📥 Download Checklist as .txt",
                data=result,
                file_name="safety_checklist.txt",
                mime="text/plain"
            )

# ── Tab 4: Project Chat ───────────────────────────────────────────────────────
with tab4:
    st.header("Construction Project Chat")
    st.write("Ask anything about construction management, regulations, materials, scheduling, or best practices.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask a construction question..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = construction_chat(st.session_state.messages)
            st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

    if st.session_state.messages:
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
