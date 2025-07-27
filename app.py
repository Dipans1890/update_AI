import streamlit as st
from crystal.project_manager_agent import CrystalProjectManagerAgent
from cynthia.business_analyst_agent import CynthiaBusinessAnalystAgent
import plotly.express as px
import pandas as pd

# Initialize agents
crystal_agent = CrystalProjectManagerAgent()
cynthia_agent = CynthiaBusinessAnalystAgent()

st.title("🌐 Autonomous AI Agents")
logo_url = "data:image/jpeg;base64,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"

st.markdown(f"""
    <div style="display: flex; align-items: center; justify-content: center; gap: 15px; margin-bottom: 20px;">
        <img src="{logo_url}" width="100">
        <h1 style="color: #1F618D; font-family: 'Segoe UI';">
            Crystal & Cynthia - Human + AI Monitoring Dashboard
        </h1>
    </div>
""", unsafe_allow_html=True)

st.write("Crystal (PM) & Cynthia (BA)")

# Sidebar to choose agent
agent_choice = st.sidebar.selectbox("Choose Agent", ["Crystal - Project Manager", "Cynthia - Business Analyst"])

if agent_choice == "Crystal - Project Manager":
    st.subheader("📊 Crystal: Project Manager Actions")
    action = st.selectbox("Select Action", [
        "Create Project Status Report",
        "Update Project Timeline",
        "Assign Task",
        "Identify Project Risks",
        "Generate Resource Allocation Plan",
        "Track Budget Status"
    ])

    project_id = st.text_input("Project ID", "PRJ001")
    
    if action == "Assign Task":
        task_id = st.text_input("Task ID", "TASK001")
        assignee = st.text_input("Assignee Email", "user@example.com")
        due_date = st.date_input("Due Date")
        if st.button("Assign Task"):
            crystal_agent.assign_task(task_id, assignee, str(due_date))
            st.success(f"✅ Task {task_id} assigned to {assignee} (due {due_date})")

    elif st.button("Run Action"):
        if action == "Create Project Status Report":
            crystal_agent.create_project_status_report(project_id, "weekly")
        elif action == "Update Project Timeline":
            crystal_agent.update_project_timeline(project_id, {"Milestone1": "Updated"})
        elif action == "Identify Project Risks":
            crystal_agent.identify_project_risks(project_id)
        elif action == "Generate Resource Allocation Plan":
            crystal_agent.generate_resource_allocation_plan(project_id)
        elif action == "Track Budget Status":
            crystal_agent.track_budget_status(project_id)
        st.success(f"✅ {action} executed for {project_id}")

else:
    st.subheader("📋 Cynthia: Business Analyst Actions")
    action = st.selectbox("Select Action", [
        "Create User Story",
        "Document Business Process",
        "Gather Requirements",
        "Analyze Business Needs",
        "Create Acceptance Criteria",
        "Prioritize Requirements"
    ])

    if action == "Create User Story":
        title = st.text_input("Title", "Login Feature")
        as_a = st.text_input("As a", "User")
        i_want = st.text_input("I want", "to login")
        so_that = st.text_input("So that", "I can access my dashboard")
        acceptance_criteria = st.text_area("Acceptance Criteria", "1. Valid credentials\n2. Error on invalid login")
        if st.button("Create User Story"):
            cynthia_agent.create_user_story(title, as_a, i_want, so_that, acceptance_criteria.split("\n"))
            st.success(f"✅ User story '{title}' created")

    elif action == "Analyze Business Needs":
        feature_desc = st.text_area("Feature Description", "This feature allows users to login securely.")
        if st.button("Analyze"):
            cynthia_agent.analyze_business_needs(feature_desc)
            st.success("✅ Business needs analyzed")

    elif st.button("Run Action"):
        st.info(f"Running action: {action}")


# ===================== CSS for Styling =====================
st.markdown("""
    <style>
    /* Background gradient */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #dfe9f3 100%);
    }
    /* Centered title styling */
    .dashboard-title {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        font-family: 'Segoe UI', sans-serif;
        color: #1F618D;
        margin-bottom: 20px;
    }
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background-color: #f0f2f6;
    }
    </style>
""", unsafe_allow_html=True)

# ===================== Sidebar Branding =====================
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/3/31/AI_logo.png", width=120)
st.sidebar.title("Crystal & Cynthia")
st.sidebar.markdown("🔹 **Project:** Autonomous Agents POC")
st.sidebar.markdown("✅ **Status:** Running")
st.sidebar.markdown("📅 **Last Update:** Today")
st.sidebar.markdown("---")
st.sidebar.info("Use this dashboard to monitor **active agents, tasks & performance** in real-time.")

# ===================== Logo + Title =====================
logo_url = "https://upload.wikimedia.org/wikipedia/commons/3/31/AI_logo.png"

st.markdown(f"""
    <div class="dashboard-title">
        <img src="{logo_url}" width="60">
        <h1>Crystal & Cynthia - Monitoring Dashboard</h1>
    </div>
""", unsafe_allow_html=True)

st.write("Welcome! Here’s a quick overview of your AI Agents' performance in real-time. ✅")

# ===================== METRICS SECTION =====================
col1, col2, col3 = st.columns(3)
col1.metric("🤖 Active Agents", 5, "+1")
col2.metric("📂 Pending Tasks", 12, "-3")
col3.metric("⚡ Response Rate", "98%", "+2%")

# Divider
st.write("---")

df = pd.DataFrame({"Agent": ["Crystal","Cynthia"], "ResponseTime":[120,95]})
fig = px.bar(df, x="Agent", y="ResponseTime", color="Agent", title="Response Time")
st.plotly_chart(fig)


# ===================== SAMPLE CHART =====================
st.subheader("📊 Agent Response Time (ms)")
chart_data = {
    "Crystal": [120, 110, 100, 130, 90],
    "Cynthia": [150, 140, 135, 160, 120]
}
st.line_chart(chart_data)

# Divider
st.write("---")

# ===================== TASK TABLE =====================
st.subheader("📋 Current Task Summary")
st.table({
    "Task": ["Data Fetching", "Query Analysis", "Report Generation"],
    "Assigned To": ["Crystal", "Cynthia", "Crystal"],
    "Status": ["Running", "Pending", "Completed"]
})

st.success("✅ Monitoring is active. Agents are performing optimally.")

# st.markdown("""
#     <style>
#     .stApp {
#         background: linear-gradient(135deg, #1e3c72, #2a5298);
#         color: white;
#     }
#     .css-18e3th9 {
#         padding: 2rem;
#         border-radius: 15px;
#         background: rgba(255,255,255,0.1);
#         backdrop-filter: blur(10px);
#     }
#     </style>
# """, unsafe_allow_html=True)
