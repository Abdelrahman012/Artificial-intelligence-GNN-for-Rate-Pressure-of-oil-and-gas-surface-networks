# Import Libraries
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import Load_data
# Page Configuration
st.set_page_config(page_title="Surface Facilities & Network AI", page_icon="🛢️", layout="wide")
# Set Title 
st.title("🛢️ Surface Facilities & Network")
col_title, col_logo = st.columns([3, 1])
with col_title:
    st.subheader("AI Digital Twin for Oil & Gas Surface Networks")
    st.markdown("""
    The system integrates:
    • Pipelines
    • Platforms capacities  
    • CPF pressure boundary 

    The system can:
    - Detect **Network Bottlenecks**
    - Monitor **Nodes Pressures & Flow Rate Change**
    - Identify **Predctive Maintenance & Run Life Time**
    - Suggest **production optimization by optimizing Gas Lift Distribuation**
    """)
with col_logo:
    st.image("assets/1769933071687.jpg", width=150) 

st.divider()

@st.cache_data
def load_all_data():
    production, all_net_data = Load_data().load_data()
    return production, all_net_data 
# Load your data
production, all_net_data = load_all_data()

# Field Summary (Facility, Platforms, wells)
st.header("📊 Aurora Field Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Wells", 184)
col2.metric("Pipeline Segments", 218)
col3.metric("Oil Producers Wells", 109)
st.divider()
########################################################
# Overview about the production
st.header("Production Trend")
# Plot oil, Gas and water production vs Time   
fig = px.line(production, x="Date", y=['Oil_Production_bbl/d', 'Gas_Production_Mscf/d', 'Water_Production_bbl/d'])
st.plotly_chart(fig, use_container_width=True)
st.divider()
