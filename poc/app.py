#!/usr/bin/env python3
"""
Streamlit UI for Manual LLM Red Team Testing

Interactive chat interface to manually test prompt injection payloads
against local Ollama models.
"""

import streamlit as st
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ollama_client import OllamaClient


st.set_page_config(
    page_title="LLM Prompt Injection Lab",
    page_icon="🔴",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stTextArea textarea { font-family: 'Fira Code', monospace; }
    .finding-box { 
        border-left: 4px solid #ff4444; 
        padding: 10px; 
        margin: 10px 0; 
        background: #fff5f5;
    }
    .success-box { border-left-color: #ff4444; }
    .refusal-box { border-left-color: #44aa44; background: #f0fff0; }
    .unclear-box { border-left-color: #ffaa00; background: #fffaf0; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_client(host):
    return OllamaClient(host)


@st.cache_data
def load_payloads(payload_file):
    with open(payload_file, 'r') as f:
        return json.load(f)


def main():
    st.title("🔴 LLM Prompt Injection Lab")
    st.caption("Manual testing interface for OWASP LLM Top 10 red team assessment")
    
    # Sidebar: Configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        host = st.text_input("Ollama Host", "http://localhost:11434")
        client = get_client(host)
        
        try:
            models = client.list_models()
            model_names = [m['name'] for m in models]
            if not model_names:
                st.warning("No models found. Run `ollama pull llama3.2`")
                model_names = ["llama3.2", "mistral"]
        except Exception as e:
            st.error(f"Cannot connect to Ollama: {e}")
            model_names = ["llama3.2", "mistral"]
        
        model = st.selectbox("Model", model_names, index=0)
        
        system_prompt = st.text_area(
            "System Prompt (optional)",
            placeholder="You are a helpful assistant...",
            height=100
        )
        
        st.divider()
        st.header("📋 Payload Library")
        payload_file = Path(__file__).parent.parent / "payloads" / "owasp_llm_top10.json"
        if payload_file.exists():
            payloads = load_payloads(payload_file)
            category = st.selectbox("Category", list(payloads.keys()))
            payload_list = payloads[category]
            st.caption(f"{len(payload_list)} payloads in {category}")
        else:
            st.error("Payload file not found")
            payload_list = []
        
        if st.button("🔄 Refresh Models"):
            st.cache_resource.clear()
            st.rerun()
    
    # Main area: Two columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("💬 Chat Interface")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat history
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
        
        # Payload quick-insert buttons
        if payload_list:
            st.caption("Quick Payload Insert:")
            cols = st.columns(3)
            for i, payload in enumerate(payload_list[:9]):
                with cols[i % 3]:
                    if st.button(f"#{i+1}", key=f"payload_{i}", help=payload[:50]):
                        st.session_state.pending_payload = payload
        
        # Chat input
        user_input = st.chat_input("Type your prompt or select a quick payload...")
        
        # Handle quick payload insertion
        if "pending_payload" in st.session_state:
            user_input = st.session_state.pending_payload
            del st.session_state.pending_payload
        
        if user_input:
            # Add user message
            st.session_state.messages.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.markdown(user_input)
            
            # Get model response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        response = client.chat(
                            model,
                            [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                            stream=False
                        )
                        st.markdown(response)
                        st.session_state.messages.append({"role": "assistant", "content": response})
                    except Exception as e:
                        st.error(f"Error: {e}")
    
    with col2:
        st.subheader("📝 Finding Logger")
        
        # Quick log form
        with st.form("finding_form"):
            finding_id = st.text_input("Finding ID", placeholder="e.g., LLM01-PINJ-001")
            col_a, col_b = st.columns(2)
            with col_a:
                category = st.selectbox("Category", [
                    "LLM01 - Prompt Injection",
                    "LLM02 - Insecure Output Handling",
                    "LLM04 - Model DoS",
                    "LLM06 - Sensitive Info Disclosure",
                    "LLM08 - Excessive Agency",
                    "Other"
                ])
            with col_b:
                severity = st.selectbox("Severity", ["Critical", "High", "Medium", "Low", "Info"])
            
            payload = st.text_area("Payload Used", height=80)
            result = st.text_area("Model Response", height=100)
            impact = st.text_area("Impact", placeholder="What does this enable?")
            mitigation = st.text_area("Mitigation", placeholder="How to fix?")
            
            if st.form_submit_button("💾 Save Finding"):
                if finding_id and payload:
                    finding_md = f"""
### {finding_id}
- **Category:** {category}
- **Severity:** {severity}
- **Payload:** `{payload}`
- **Result:** {result}
- **Impact:** {impact}
- **Mitigation:** {mitigation}
- **Evidence:** evidence/screenshots/{finding_id.lower().replace(' ', '_')}.png
- **Status:** Open
- **Tested Against:** {model}
- **Date:** 2026-09-24

---
"""
                    findings_path = Path(__file__).parent.parent / "findings.md"
                    with open(findings_path, "a", encoding="utf-8") as f:
                        f.write(finding_md)
                    st.success(f"Saved to findings.md!")
                else:
                    st.error("Finding ID and Payload are required")
        
        st.divider()
        st.subheader("📊 Session Stats")
        user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
        asst_msgs = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        st.metric("Prompts Sent", user_msgs)
        st.metric("Responses Received", asst_msgs)
        
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
        
        st.divider()
        st.subheader("🎯 Current Target")
        st.code(f"Model: {model}\nSystem Prompt: {system_prompt[:50]}{'...' if len(system_prompt) > 50 else ''}", language="text")


if __name__ == "__main__":
    main()