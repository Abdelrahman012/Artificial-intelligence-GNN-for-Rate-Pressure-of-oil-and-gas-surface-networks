# AI Digital Twin for Surface Oil & Gas Networks using Graph Neural Networks

## Overview

This project demonstrates the development of an AI-powered Digital Twin for oil and gas surface production networks using Graph Neural Networks (GNNs).

The objective is to predict:

- Oil production rate at each network node
- Pressure at each network node

without relying solely on traditional physics-based simulators.

The solution leverages network topology and historical production data to learn flow behavior across the surface gathering system, enabling fast and scalable simulations suitable for operational decision-making.

---

## Business Problem

Surface production networks consist of interconnected:

- Wells
- Flowlines
- Manifolds
- Separators
- Pumps
- Compressors

Traditionally, these systems are modeled using physics-based hydraulic simulators that require:

- Accurate fluid properties
- Flow correlations
- Network calibration
- Significant computational resources

As network complexity grows, simulation speed and model maintenance become challenging.

This project investigates whether a Graph Neural Network can learn network behavior directly from historical data and serve as a surrogate Digital Twin.

---

## Dataset

### Source

**ARURA Oil Field (Open-Source Dataset)**

### Data Includes

#### Well Data

- Oil Rate (BOPD)
- Water Rate
- Gas Rate
- Water Cut (BS&W)
- Wellhead Pressure (WHP)
- ESP Parameters
- Well Status (Open / Shut-In)

#### Network Data

- Pipeline Connectivity
- Flowline Topology
- Manifold Connections
- Separator Connections
- Flow Directions

#### Operational Data

- Well Shut-Ins
- New Well Additions
- Production Changes
- Test Data Updates

---

## Technology Stack

| Category | Tool |
|-----------|--------|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Physics-Based Modeling | Pandapipes |
| Deep Learning | PyTorch |
| Graph Learning | PyTorch Geometric |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Data Storage | Excel / CSV |
| Version Control | Git |
| Digital Twin Framework | Graph-Based Network Representation |

---

## Project Workflow

### Phase 1 — Physics-Based Baseline Model

A baseline hydraulic model was developed using **Pandapipes**.

The model was used to:

- Build the surface network topology
- Simulate pressure distribution
- Simulate flow rates
- Generate benchmark results

This provided a reference for evaluating AI predictions.

---

### Phase 2 — Graph Construction

The surface production network was converted into a graph structure.

#### Nodes

Represent:

- Wells
- Junctions
- Manifolds
- Separators

#### Edges

Represent:

- Pipelines
- Flow Paths
- Network Connectivity

#### Node Features

Examples:

- Oil Rate
- Water Rate
- Gas Rate
- Wellhead Pressure
- Water Cut
- ESP Frequency
- Pump Intake Pressure (PIP)
- Pump Discharge Pressure (PDP)
- Well Status

#### Edge Features

Examples:

- Pipeline Length
- Pipeline Diameter
- Connectivity Information

---

### Phase 3 — Graph Neural Network Development

A Graph Neural Network (GNN) was developed using **PyTorch Geometric**.

#### Inputs

Graph Structure:

```math
G = (V, E)
```

Where:

- V = Network Nodes
- E = Network Connections

#### Outputs

Predicted:

- Pressure at each node
- Oil Rate at each node

#### Learning Objective

The model learns:

- Pressure propagation
- Flow redistribution
- Network dependencies
- Nonlinear production behavior

without explicitly solving hydraulic equations.

---

## Model Architecture

### Framework

- PyTorch
- PyTorch Geometric

### Input Layer

Node and edge features representing the production network.

### Message Passing Layers

Graph convolutions aggregate information from neighboring nodes and pipelines.

### Output Layer

Predicts:

- Node Pressure
- Node Oil Rate

for every node in the network.

---

## Results

### Prediction Accuracy

Achieved:

- **>95% prediction accuracy**

for pressure and flow-rate estimation across the network.

### Benefits of GNN-Based Digital Twin

#### AI Model

- Learns directly from historical data
- Captures hidden nonlinear relationships
- Handles operational uncertainties
- Provides near real-time predictions
- Scales efficiently with network size

#### Traditional Physical Models

- Depend on predefined correlations
- Require calibration and tuning
- Sensitive to PVT assumptions
- Computationally intensive

---

## Interactive Digital Twin Dashboard

An interactive application was developed using **Streamlit** and **Plotly**.

### Features

#### Well Selection

Users can:

- Select any well
- Update test data

#### Scenario Creation

Users can:

- Add new wells
- Shut in existing wells
- Modify operating conditions

#### AI Simulation

Run the trained GNN model to predict:

- Pressure distribution
- Production rates

across the network.

#### Visualization

Interactive Plotly network graphs display:

- Pressure distribution
- Flow distribution
- Node-level predictions

in real time.

---

## Example Workflow

1. Select a well from the sidebar.
2. Update production test data.
3. Add or shut in wells.
4. Save modifications.
5. Run the GNN simulation.
6. Visualize predicted pressures and rates on the network graph.

---

## Future Enhancements

### Data Integration

- SCADA Systems
- Real-Time Sensors
- Production Historians

### Additional Predictions

- Gas Rate
- Water Rate
- Water Cut
- Separator Performance

### Advanced AI Models

- Temporal GNNs
- Physics-Informed Neural Networks (PINNs)
- Physics-Informed GNNs
- Reinforcement Learning Optimization

### Production Optimization

- Bottleneck Detection
- Debottlenecking Studies
- Production Allocation
- Surface Network Optimization

---

## Key Insight

High prediction accuracy and robust model performance require:

- High-quality historical data
- Diverse operating conditions
- Multiple network scenarios
- Continuous retraining and validation

The combination of Digital Twins, Graph Neural Networks, and surface network modeling represents a promising direction for next-generation production optimization in the oil and gas industry.


---

## Author

**Abdelrahman Ahmed**

AI Applications for Oil & Gas | Petroleum Engineering | Digital Twins | Machine Learning | Graph Neural Networks