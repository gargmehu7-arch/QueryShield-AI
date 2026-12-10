import time
import os
import pandas as pd
import streamlit as st
from db_utils import get_db_schema, execute_safe_sql
from llm_engine import generate_sql, fix_sql_error
from logger import log_query, LOG_FILE

st.set_page_config(page_title="QueryShield AI", page_icon="🛡️", layout="wide")

st.title("🛡️ QueryShield AI — Enterprise Text-to-SQL Engine")
st.caption("Zero-Trust Guardrails • Schema-Only Privacy • Self-Healing SQL Pipeline")

tab1, tab2 = st.tabs(["📊 AI Data Analyst", "🔒 Security & Audit Logs"])

with tab1:
    schema = get_db_schema()
    with st.expander("View Database Schema (Sent to LLM — Zero PII Exposed)"):
        st.code(schema, language="sql")

    question = st.text_input("Ask a business question in plain English / Hinglish:", placeholder="e.g., Kis city me sabse zyada orders Returned hue hain?")

    if st.button("Run Query", type="primary") and question:
        start_time = time.time()
        retries = 0
        sql_query = ""
        
        try:
            with st.spinner("Generating & validating SQL..."):
                sql_query = generate_sql(question, schema)
                
                while retries <= 2:
                    try:
                        df = execute_safe_sql(sql_query)
                        break
                    except PermissionError as pe:
                        raise pe
                    except Exception as db_err:
                        if retries == 2:
                            raise db_err
                        retries += 1
                        sql_query = fix_sql_error(question, sql_query, str(db_err), schema)

            latency = (time.time() - start_time) * 1000
            status = "SELF-HEALED" if retries > 0 else "SUCCESS"
            log_query(question, sql_query, status, latency, retries)

            st.success(f"Query executed in {round(latency)} ms | Status: {status} (Retries: {retries})")
            
            col1, col2 = st.columns([1, 1])
            with col1:
                st.subheader("📋 Query Result")
                st.dataframe(df, use_container_width=True)
            
            with col2:
                st.subheader("📈 Auto Visualization")
                num_cols = df.select_dtypes(include=["number"]).columns.tolist()
                cat_cols = df.select_dtypes(exclude=["number"]).columns.tolist()
                if len(num_cols) >= 1 and len(cat_cols) >= 1:
                    st.bar_chart(df.set_index(cat_cols[0])[num_cols[0]])
                else:
                    st.info("Chart requires at least 1 text column and 1 numeric column.")

            with st.expander("🔍 Inspect Generated SQL"):
                st.code(sql_query, language="sql")

        except PermissionError as pe:
            latency = (time.time() - start_time) * 1000
            log_query(question, sql_query, "BLOCKED_SECURITY", latency, retries)
            st.error(f"🚨 {pe}")
            st.code(sql_query, language="sql")

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            log_query(question, sql_query, "FAILED", latency, retries)
            st.error(f"❌ Execution Failed: {e}")

with tab2:
    st.subheader("Enterprise Governance & Latency Telemetry")
    if os.path.exists(LOG_FILE):
        logs_df = pd.read_csv(LOG_FILE)
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Queries", len(logs_df))
        m2.metric("Security Blocks", len(logs_df[logs_df["Status"] == "BLOCKED_SECURITY"]))
        m3.metric("Avg Latency (ms)", round(logs_df["Latency_ms"].mean(), 1))
        st.dataframe(logs_df.iloc[::-1], use_container_width=True)
    else:
        st.info("Abhi tak koi query run nahi hui hai. Tab 1 me pehla sawal poochein!")
