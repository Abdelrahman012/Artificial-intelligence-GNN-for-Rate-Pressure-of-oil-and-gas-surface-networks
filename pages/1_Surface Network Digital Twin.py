import pandas as pd
import numpy as np
import plotly.graph_objects as go
import networkx as nx
import streamlit as st
from Home import all_net_data
from models.train import preprocessing
from models.predict import predict_gnn 

# Define Page Configuaration
st.set_page_config(page_title="Surface Network Digital Twin", page_icon="🕸️", layout="wide")
st.title("🕸️ Surface Network Digital Twin")
# Make sure that the user doesnot press the run button to Visualize the Network
if "net_data" not in st.session_state:
    st.session_state.net_data = all_net_data.copy()
if "run_gnn_count" not in st.session_state:
    st.session_state.run_gnn_count = 0

all_net_data = st.session_state.net_data

########################################################################################################################
# SIDEBAR
st.sidebar.header("Controls")
### Side bar for platform
platform_lst = sorted(
    st.session_state.net_data.loc[
        st.session_state.net_data["Upstream_Node_ID"].str.contains("PLAT", case=False, na=False),
        "Upstream_Node_ID"
    ].unique().tolist()
)

selected_plat = st.sidebar.selectbox(
    "Select platform",
    options=platform_lst,
    key="Platform"
)
######################################
### Side bar for wells
all_net_plat_filtered = st.session_state.net_data[st.session_state.net_data["Platform_ID"] == selected_plat]
well_list = sorted(
    all_net_plat_filtered.loc[
        (~all_net_plat_filtered["Upstream_Node_ID"].str.contains("PLAT", case=False, na=False)) &
        (all_net_plat_filtered["Status"] =="Producing"),
        "Upstream_Node_ID"
    ].unique().tolist()
)

selected_well = st.sidebar.selectbox(
    "Select Well",
    options=well_list,
    key="Well"
)
###########################################################################################################################





###########################################################################################################################
# Filter Data
# ************
# as per platform
print(all_net_plat_filtered["Oil_Production_bbl/d"])
total_oil = np.sum(all_net_plat_filtered["Oil_Production_bbl/d"])
total_gas = np.sum(all_net_plat_filtered["Gas_Production_Mscf/d"])
total_water = np.sum(all_net_plat_filtered["Water_Production_bbl/d"])
active_wells = (all_net_plat_filtered["Status"].astype(str).str.lower() == "producing").sum()
###################################################
# Filter the selected well data for Well table View
selected_well_df = all_net_plat_filtered[all_net_plat_filtered["Upstream_Node_ID"] == selected_well]
editable_cols = [
    "Segment_ID",
    "Upstream_Node_ID",
    "Downstream_Node_ID",
    "Flowing_Casing_Pressure_psi",
    "BBl/day", 
    "API_Gravity", 
    "Viscosity_cP",
    "Length_km",
    "Diameter_inch", 
    "Roughness_mm", 
    "Elevation_Change_m"
]
# updated data frame
well_edit_df = selected_well_df[editable_cols].copy()
#####################################################################################################################

#######################################################################################################################

################################
# highlight_segments = top_bottlenecks["segment_id"].tolist()


def draw_network(df, Bottleneck_segments):
    G = nx.DiGraph()
    # Add Edges
    for _, row in df.iterrows():
        G.add_edge(row["Upstream_Node_ID"], row["Downstream_Node_ID"], segment_id=row["Segment_ID"])
    # Create a dictionary of the position of each node
    pos = {}
    for _, row in df.iterrows():
        pos[row["Upstream_Node_ID"]] = (row["Start_X"], row["Start_Y"])
        pos[row["Downstream_Node_ID"]] = (row["End_X"], row["End_Y"])

    if len(pos) < len(G.nodes()):
        spring_pos = nx.spring_layout(G, seed=42)
        for node in G.nodes():
            if node not in pos:
                pos[node] = spring_pos[node]
    #edges
    edge_x, edge_y, hot_x, hot_y = [], [], [], []
   

    for u, v, data in G.edges(data=True):
        x0, y0 = pos[u]
        x1, y1 = pos[v]
        
        segment_id = data["segment_id"]

        if segment_id in Bottleneck_segments:
            hot_x += [x0, x1, None]
            hot_y += [y0, y1, None]
        else:
            edge_x += [x0, x1, None]
            edge_y += [y0, y1, None]
    #nodes
    node_x, node_y, node_text, hover_text = [], [], [], []
    for node in G.nodes():
        if node == "AUR-CPF-01":    
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(node) 
            # Get node data (filter from dataframe)
            oil = df.loc[df["Downstream_Node_ID"].str.contains("CPF", case=False, na=False), "BBl/day"].sum()
            tubing = 250
            hover_text.append(
                f"<b>{node}</b><br>"
                f"Oil: {oil:,.0f} bopd<br>"
                f"Tubing P: {tubing:.0f} psi<br>"
            )
            continue
            
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        node_text.append(node)
        node_data = df[df["Upstream_Node_ID"] == node]
        if not node_data.empty:
            oil = node_data["BBl/day"].mean()
            tubing = node_data["src_pred"].mean()
            hover_text.append(
                f"<b>{node}</b><br>"
                f"Oil: {oil:,.0f} bopd<br>"
                f"Tubing P: {tubing:.0f} psi<br>"
            )
        else:
            hover_text.append(f"<b>{node}</b><br>No data")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=edge_x, y=edge_y, mode="lines",
        line=dict(width=3, color="gray"), name="Network"
    ))
   
    if len(hot_x) > 0:
        fig.add_trace(go.Scatter(
            x=hot_x, y=hot_y, mode="lines",
            line=dict(width=5, color="red"), name="Bottleneck"
        ))

    fig.add_trace(go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=node_text,
        textposition="top center",
        marker=dict(size=14, color="deepskyblue"),
        hovertext=hover_text,
        hoverinfo="text",   # IMPORTANT
        name="Nodes"
    ))
    fig.update_layout(
        template="plotly_dark",
        height=520,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )
    return fig
###################################################################################################################################################


#################################################################################################################################################
# Configure Digital Twin Page: ------>
#########################################################
# Data summary oil & gas & water as per Platform
st.subheader(f"{selected_plat}")
c1, c2, c3, c4 = st.columns(4)
c1.metric(f"Total Oil Production", f"{total_oil:,.0f} bopd")
c2.metric(f"Gas Production", f"{total_gas:,.0f} Mscf/d")
c3.metric("Water Production", f"{total_water:,.0f} bpd")
c4.metric("Active Wells", f"{active_wells}")

#####################################################################

#######################################################################
# Edit Wells Table Data
st.subheader(f"Update the Data of {selected_well} Well")

edited_df = st.data_editor(
    well_edit_df,
    use_container_width=True,
    num_rows="dynamic",   
    key="well_editor"
)
# Save Changes and optionally update network immediately
if st.button("Save Changes"):
    for idx, row in edited_df.iterrows():
        mask = (
            (st.session_state.net_data["Segment_ID"] == row["Segment_ID"]) &
            (st.session_state.net_data["Upstream_Node_ID"] == selected_well) &
            (st.session_state.net_data["Platform_ID"] == selected_plat)
        )
        for col in editable_cols:
            st.session_state.net_data.loc[mask, col] = row[col]
  
    st.success("Well data updated successfully!")

    # network update
    st.session_state.run_gnn_count += 1


b1, b2 = st.columns(2)

st.divider()
###########################################################################
# Initialize your button
st.markdown("""
<style>
button[kind="secondary"] {
    background-color: #dc3545 !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

if st.button("Run GNN Model to Simulate", type="secondary"):
    st.session_state.run_gnn_count += 1

if st.session_state.run_gnn_count > 0:
    st.subheader("Network Visualization")
    with st.spinner("Running GNN model..."):
        import time
        time.sleep(1)

    #################################################################################
    # Run the model to predict 
    all_net_data_torch = preprocessing().preprocessing_GNN( all_net_data=st.session_state.net_data, i=0)

    all_edge_df_predicted = predict_gnn().predict_gnn(data=all_net_data_torch)
    
    net_data = st.session_state.net_data.merge(all_edge_df_predicted, left_on=["Upstream_Node_ID","Downstream_Node_ID"],
                                                right_on=["src","dst"],how="left").reset_index(drop=True)
    ##################################################################################
    # Bottlenecks
    net_data["delta-p"] = net_data["src_pred"] - net_data["dst_pred"]
    net_data["Bottleneck"] = net_data[net_data["delta-p"] > net_data["Operating_Pressure_psi"]]["Segment_ID"]
    # Bottlenecks segement that Delta_Pressure Exceeds the operating Pressure
    Bottleneck_segments = []
    for i, row in net_data.dropna(subset=["Bottleneck", "Status"]).iterrows():
        if row["Status"] == "Producing":
            Bottleneck_segments.append(row["Segment_ID"])
        
    net_data.to_csv("Data/node.csv")
    ##################################################
    # Plot your Network Visualization
    net_visualization, Bottlenecks = st.columns([5, 1])
    with net_visualization:
        st.plotly_chart(draw_network(net_data, Bottleneck_segments), use_container_width=True, 
                        key=f"network_{st.session_state.run_gnn_count}")
    # Bottlnecks
    with Bottlenecks:
        st.subheader("BOTTLNECKS")
        for i, row in net_data.dropna(subset=["Bottleneck", "Status"]).iterrows():
            if row["Status"] == "Producing":
                st.write(f" **{row["Segment_ID"]}** - {row["Upstream_Node_ID"]} \nExceeds\
                          operating by ({int(row["delta-p"])} PSI)")
        
    
    #####################################################
    # plot Net Dataframe
    st.caption(f"Model runs: {st.session_state.run_gnn_count}")
    net_data = net_data.drop_duplicates(subset="Upstream_Node_ID", keep="last").reset_index(drop=True)
    st.write(net_data[["Upstream_Node_ID", "BBl/day", "src_pred"]])

else:
    st.info("Click 'Run GNN Model' to predict Oil & Rate at each network Nodes using AI GNN Neural Model")


