import streamlit as st
import pandas as pd
import json
from config import kafka_config

st.set_page_config(page_title="Upload Data", layout="centered")

st.title("📊 Upload File & Input Data")
kafka_config.produce_config()

name = st.text_input("Name")
division = st.text_input("Division")

uploaded_file = st.file_uploader(
    "Upload Excel or CSV file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("✅ File uploaded successfully!")

        st.write("### 📄 Data Preview")
        st.dataframe(df.head())

        data_json = df.to_dict(orient="records")

        payload = {
            "name": name,
            "division": division,
            "data": data_json
        }
        # json_output = json.dumps(payload, indent=2, default=str)

        if st.button("🚀 Send"):
            kafka_config.send_msg(payload)
            st.success("✅ Data sent to Kafka!")

    except Exception as e:
        st.error(f"❌ Error reading file: {e}")