import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(page_title="INGRES AI Chatbot", layout="wide")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/groundwater_dataset.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df

df = load_data()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Function to get answer for each question
def get_answer(question):
    if question == "List all districts":
        districts = df["name_of_district"].unique()
        return f"Available districts: {', '.join(districts[:15])}..."
    
    elif question == "Average total annual extraction":
        avg_extraction = df["total_annual_extraction"].mean()
        return f"Average total annual extraction across districts: {avg_extraction:.2f} MCM"
    
    elif question == "Top 10 districts by total extraction":
        top_districts = df.nlargest(10, "total_annual_extraction")[["name_of_district", "total_annual_extraction"]]
        result = "Top 10 districts by total extraction:\n"
        for _, row in top_districts.iterrows():
            result += f"• {row['name_of_district']}: {row['total_annual_extraction']:.2f} MCM\n"
        return result
    
    elif question == "Top 10 districts by irrigation extraction":
        top_districts = df.nlargest(10, "irrigation_-_annual_extraction")[["name_of_district", "irrigation_-_annual_extraction"]]
        result = "Top 10 districts by irrigation extraction:\n"
        for _, row in top_districts.iterrows():
            result += f"• {row['name_of_district']}: {row['irrigation_-_annual_extraction']:.2f} MCM\n"
        return result
    
    elif question == "Top 10 districts by industrial extraction":
        top_districts = df.nlargest(10, "industrial_-_annual_extraction")[["name_of_district", "industrial_-_annual_extraction"]]
        result = "Top 10 districts by industrial extraction:\n"
        for _, row in top_districts.iterrows():
            result += f"• {row['name_of_district']}: {row['industrial_-_annual_extraction']:.2f} MCM\n"
        return result
    
    elif question == "Top 10 districts by domestic extraction":
        top_districts = df.nlargest(10, "domestic_-_annual_extraction")[["name_of_district", "domestic_-_annual_extraction"]]
        result = "Top 10 districts by domestic extraction:\n"
        for _, row in top_districts.iterrows():
            result += f"• {row['name_of_district']}: {row['domestic_-_annual_extraction']:.2f} MCM\n"
        return result
    
    elif question == "Average stage of groundwater extraction":
        avg_stage = df["stage_of_gw_extraction_(%)"].mean()
        return f"Average stage of groundwater extraction: {avg_stage:.2f}%"
    
    elif question == "Monsoon vs Non-monsoon recharge comparison":
        monsoon = df["monsoon_season_recharge_from_rainfall"].mean() + df["monsoon_season_recharge_from_other_sources"].mean()
        non_monsoon = df["non-monsoon_season_recharge_from_rainfall"].mean() + df["non-monsoon_season_recharge_from_other_sources"].mean()
        return f"Average Monsoon Recharge: {monsoon:.2f} MCM\nAverage Non-Monsoon Recharge: {non_monsoon:.2f} MCM"
    
    elif question == "Net groundwater availability for future":
        avg_future = df["net_gw_availability_for_future"].mean()
        return f"Average Net Groundwater Availability for Future: {avg_future:.2f} MCM"
    
    elif question == "Total annual groundwater recharge average":
        avg_recharge = df["total_annual_groundwater_recharge"].mean()
        return f"Average Total Annual Groundwater Recharge: {avg_recharge:.2f} MCM"
    
    elif question == "Annual extractable groundwater resource":
        avg_resource = df["annual_extractable_groundwater_resource"].mean()
        return f"Average Annual Extractable Groundwater Resource: {avg_resource:.2f} MCM"
    
    elif question == "Total natural discharges average":
        avg_discharge = df["total_natural_discharges"].mean()
        return f"Average Total Natural Discharges: {avg_discharge:.2f} MCM"
    
    elif question == "GW allocation for domestic use (2025)":
        avg_allocation = df["annual_gw_allocation_for_domestic_use_(2025)"].mean()
        return f"Average Annual GW Allocation for Domestic Use (2025): {avg_allocation:.2f} MCM"

# Title
st.title("💧 INGRES AI Chatbot")
st.write("Welcome to the AI-driven ChatBOT for INGRES groundwater data analysis")

# Available Questions in Sidebar
st.sidebar.header("📝 Available Questions")
st.sidebar.write("Click on any question to ask:")

questions = [
    "List all districts",
    "Average total annual extraction", 
    "Top 10 districts by total extraction",
    "Top 10 districts by irrigation extraction",
    "Top 10 districts by industrial extraction", 
    "Top 10 districts by domestic extraction",
    "Average stage of groundwater extraction",
    "Monsoon vs Non-monsoon recharge comparison",
    "Net groundwater availability for future",
    "Total annual groundwater recharge average",
    "Annual extractable groundwater resource", 
    "Total natural discharges average",
    "GW allocation for domestic use (2025)"
]

# Create buttons for each question
for question in questions:
    if st.sidebar.button(question, key=question):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": question})
        # Get and add assistant response
        answer = get_answer(question)
        st.session_state.messages.append({"role": "assistant", "content": answer})

# Display chat messages
st.subheader("💬 Chat Interface")

if len(st.session_state.messages) == 0:
    st.info("👈 Please select a question from the sidebar to start chatting!")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat History"):
    st.session_state.messages = []
    st.rerun()
