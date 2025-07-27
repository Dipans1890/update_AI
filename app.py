import streamlit as st
from crystal.project_manager_agent import CrystalProjectManagerAgent
from cynthia.business_analyst_agent import CynthiaBusinessAnalystAgent

# Initialize agents
crystal_agent = CrystalProjectManagerAgent()
cynthia_agent = CynthiaBusinessAnalystAgent()

st.title("🤖 Autonomous AI Agents")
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