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

logo_url = "https://upload.wikimedia.org/wikipedia/commons/3/31/AI_logo.png"

st.markdown(f"""
    <div style="display: flex; align-items: center; justify-content: center; gap: 15px;">
        <img src="data:image/jpeg;base64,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" width="60">
        <h1 style="color: #1F618D; font-family: 'Segoe UI';">Crystal & Cynthia - Monitoring Dashboard</h1>
    </div>
""", unsafe_allow_html=True)
# ✅ Example card
st.markdown('<div class="glass-card"> Real-time Monitoring Enabled</div>', unsafe_allow_html=True)
st.markdown("""
    <style>
    .custom-button {
        background: linear-gradient(90deg, #1ABC9C, #16A085);
        color: white;
        padding: 10px 20px;
        border-radius: 8px;
        font-size: 18px;
        text-align: center;
        transition: 0.3s;
    }
    .custom-button:hover {
        background: linear-gradient(90deg, #16A085, #1ABC9C);
        cursor: pointer;
    }
    </style>
    <div class="custom-button">🚀 Launch Monitoring</div>
""", unsafe_allow_html=True)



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

# ✅ Inject Custom CSS
st.markdown("""
    <style>
    /* Background color */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }

    /* Title styling */
    .big-title {
        font-size: 40px;
        font-weight: 700;
        color: #2E4053;
        text-align: center;
        padding: 10px;
    }

    /* Card-like sections */
    .glass-card {
        background: rgba(255, 255, 255, 0.7);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 30px rgba(0,0,0,0.1);
        backdrop-filter: blur(10px);
    }
    </style>
""", unsafe_allow_html=True)

