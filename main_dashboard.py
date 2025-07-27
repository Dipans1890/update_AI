import streamlit as st
import os
import json
from shared.cosmos_db_utils import get_agent_memory, get_project_context
from shared.model_monitor import ModelPerformanceMonitor
from shared.telemetry import log_error_to_telemetry
from dotenv import load_dotenv

# Load environment (.env.dev by default)
ENV = os.getenv("ENV", "development")
env_file = f"config/.env.{ 'dev' if ENV=='development' else ENV }"
load_dotenv(env_file)

# Title
st.set_page_config(page_title="Agent Monitoring Dashboard", layout="wide")
st.title("🤖 Crystal & Cynthia - Monitoring Dashboard")

# Tabs
tabs = st.tabs(["📂 Project Context", "🧠 Agent Memory", "📊 Performance Monitor", "⚠️ Alerts Test"])

# ===========================
# 📂 TAB 1: Project Context
# ===========================
with tabs[0]:
    st.header("📂 Project Context Viewer")
    project_id = st.text_input("Enter Project ID", value="PRJ123")
    if st.button("Fetch Project Context"):
        context = get_project_context(project_id)
        if context:
            st.json(context)
        else:
            st.warning("❌ Project context not found.")

# ===========================
# 🧠 TAB 2: Agent Memory
# ===========================
with tabs[1]:
    st.header("🧠 Agent Memory Viewer")
    project_id_mem = st.text_input("Enter Project ID for Memory", value="PRJ123")
    if st.button("Fetch Agent Memory"):
        memories = get_agent_memory(project_id_mem)
        if memories:
            for mem in memories:
                st.subheader(f"📝 {mem.get('memory_type').capitalize()} Memory")
                st.json(mem)
        else:
            st.warning("❌ No memory found for this project.")

# ===========================
# 📊 TAB 3: Performance Monitor
# ===========================
with tabs[2]:
    st.header("📊 Model Performance Metrics")
    
    # Simulated Performance Data
    monitor = ModelPerformanceMonitor()
    # Simulate some responses
    monitor.record_response(1200, success=True)
    monitor.record_response(3500, success=False)
    monitor.record_response(2000, success=True)
    
    avg_latency = monitor.average_latency()
    fail_rate = monitor.failure_rate()
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Average Latency (ms)", f"{avg_latency:.2f}")
    with col2:
        st.metric("Failure Rate (%)", f"{fail_rate:.2f}")
    
    st.write("**Health Status:**", monitor.health_status())

# ===========================
# ⚠️ TAB 4: Alert Testing
# ===========================
with tabs[3]:
    st.header("⚠️ Trigger Test Alert")
    if st.button("Send Test Teams Alert"):
        log_error_to_telemetry("Test Alert: Manual trigger from Streamlit dashboard")
        st.success("✅ Test alert logged to Azure App Insights. If configured, Teams webhook will also receive it.")
