# Smart Traffic Congestion Analysis in Pune City

This repository contains the complete implementation of a business data analytics project that analyzes traffic congestion patterns in Pune using GTFS (General Transit Feed Specification) data. The project combines statistical data processing, machine learning, and Power BI dashboards to generate actionable insights for urban transport stakeholders, commuters, and city planners.

---

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Objectives](#objectives)
- [Solution Highlights](#solution-highlights)
- [System Architecture](#system-architecture)
- [Methodology and Workflow](#methodology-and-workflow)
- [Dataset Description](#dataset-description)
- [Feature Engineering](#feature-engineering)
- [Machine Learning Model](#machine-learning-model)
- [Data Visualization](#data-visualization)
- [Key Insights](#key-insights)
- [Conclusion](#conclusion)
- [References](#references)
- [Contributors](#contributors)

---

## Overview

Urban transportation systems face significant challenges due to increasing congestion, particularly in fast-growing cities like Pune, India. Public buses, a backbone of Pune’s transit infrastructure, are often delayed due to unpredictable traffic conditions.

This project addresses the problem using a data-centric approach. By analyzing structured transit data (GTFS format), deriving congestion metrics such as the Speed Reduction Index (SRI), and training supervised ML models, we offer an end-to-end pipeline for traffic congestion assessment and prediction. The results are presented through interactive Power BI dashboards tailored for urban mobility decision-making.

---

## Problem Statement

Traditional traffic monitoring systems often rely on GPS data or simulations and lack the predictive capability to support dynamic decision-making. There is a need for a scalable, data-driven framework that can:

- Quantify and classify congestion using real-world data
- Identify temporal and spatial traffic patterns
- Enable predictive traffic analysis and rerouting strategies

---

## Objectives

- Utilize GTFS transit data from PMPML to build a structured, analyzable dataset
- Define a custom congestion metric: Speed Reduction Index (SRI)
- Perform feature engineering and exploratory data analysis (EDA)
- Train a machine learning model to classify congestion levels
- Build a Power BI dashboard to visualize patterns and predictions
- Provide data-driven recommendations for traffic decongestion

---

## Solution Highlights

- Uses GTFS data, an open standard format widely used for public transit schedules
- Introduces Speed Reduction Index (SRI) to assess congestion analytically
- Employs a Random Forest Classifier for congestion prediction
- Implements Power BI visualizations for temporal, spatial, and categorical analysis
- Allows filtering by time slot, congestion category, and route

---

## System Architecture

The solution architecture follows these stages:

1. **Data Collection**: Extraction of GTFS files including `trips.txt`, `stop_times.txt`, `routes.txt`, and `shapes.txt` from PMPML.
2. **Data Cleaning and Preprocessing**: Removal of nulls, inconsistencies, negative durations; timestamp standardization.
3. **Feature Engineering**: Computation of speed, SRI, Haversine distance, and time-slot categorization.
4. **Model Development**: Training a Random Forest classifier using engineered features.
5. **Visualization**: Development of dashboards using Power BI for stakeholder interaction.

---

## Methodology and Workflow

**Phase 1: Data Collection**
- Source: Pune Mahanagar Parivahan Mahamandal Limited (PMPML)
- Format: GTFS
- Files Used: `trips.txt`, `stop_times.txt`, `routes.txt`, `shapes.txt`

**Phase 2: Data Preprocessing**
- Null value removal and validation
- Duration computation between stop pairs
- Timestamp normalization and schedule alignment

**Phase 3: Exploratory Data Analysis (EDA)**
- Trend identification over hours, routes, and congestion categories
- Outlier detection and density analysis

**Phase 4: Feature Engineering**
- Haversine distance between consecutive stops
- Speed = Distance / Time
- Speed Reduction Index (SRI) = (Expected Speed - Actual Speed) / Expected Speed
- Time of day categorization: Morning (8–10 AM), Afternoon (1–3 PM), Evening (5–7 PM)

**Phase 5: Machine Learning Model**
- Model: Random Forest Classifier
- Input Features: Speed, SRI, Time Slot, Encoded Trip ID
- Target Variable: Congestion Category
- Evaluation Metrics: Accuracy, Precision, Recall, Confusion Matrix

**Phase 6: Visualization**
- Tools: Power BI Desktop
- Filters: Time slot, congestion level, route
- Visual Types: Line charts, bar charts, scatter plots, pie charts, area graphs, and bubble plots

---

## Dataset Description

**Source**: PMPML GTFS (General Transit Feed Specification)

**Scope**: One full operational weekday in Pune, 2021

**Statistics**:
- 21,804 journey records
- 5,624 distinct stops
- 366 operational routes

**Derived Features**:
- SRI (Speed Reduction Index)
- Average Speed
- Congestion Category (based on SRI thresholds):
  - Very Smooth (< 0)
  - Smooth (0 to <2.5)
  - Mild Congestion (2.5 to <5)
  - Heavy Congestion (≥5)

---

## Machine Learning Model

**Algorithm**: Random Forest Classifier

**Input Variables**:
- Average Speed
- Time Slot (categorical)
- Trip ID (encoded)
- SRI

**Target Variable**: Congestion Category (Very Smooth, Smooth, Mild, Heavy)

**Performance Evaluation**:
- Accuracy Score
- Confusion Matrix
- Precision and Recall for each class

---

## Data Visualization

Built using Power BI to enable non-technical stakeholders to:
- Understand hourly congestion patterns
- Compare congestion by time slot and region
- Analyze number of trips vs. speed vs. congestion (bubble chart)
- Examine peak-hour traffic distribution

**Visuals Include**:
- Congestion Level Distribution (Pie Chart)
- Time-Wise Speed Fluctuations (Line Chart)
- Peak Hour Congestion Comparison (Bar Chart)
- Trips vs. Congestion Analysis (Bubble Chart)
- Speed vs. SRI Relationship (Area Chart)
- Congestion Clustering (Scatter Plot)
- Hourly Pattern of Congestion (Stacked Bar Chart)

---

## Key Insights

- Morning traffic is smoother compared to the evening, which sees the most significant speed reductions.
- High congestion is typically associated with low-speed zones and specific peak hours.
- The afternoon slot sees the highest trip count but also has a higher percentage of smooth trips.
- Speed and SRI are inversely correlated; higher SRI indicates lower speed and higher congestion.

---

## Conclusion

This project demonstrates the effectiveness of combining structured public transit data with advanced analytics and machine learning to derive meaningful insights into urban traffic. The solution provides:

- A replicable framework for traffic analysis in Indian cities
- Actionable insights for transport authorities and city planners
- A foundation for real-time, automated congestion monitoring systems using APIs and IoT sensors

Future improvements may include:
- Real-time API integration for live data feeds
- Incorporation of weather and road condition parameters
- Extension to private vehicle congestion modeling

---

## References

1. [GTFS Documentation – Google Developers](https://developers.google.com/transit/gtfs)
2. [Kaggle – GTFS Traffic Prediction Dataset](https://www.kaggle.com/datasets/niharikadhandha/gtfs-traffic-prediction-dataset)
3. [PMPML Official Portal](https://www.pmpml.org)
4. [Power BI for Smart Cities – Microsoft Docs](https://learn.microsoft.com/en-us/power-bi/solutions/power-bi-smart-cities)
5. [INRIX Global Traffic Scorecard](https://inrix.com/scorecard)
6. [QGIS Plugins – GTFS-GO](https://plugins.qgis.org/plugins/GTFS-GO/)
7. [Urban Mobility Research – SpringerLink, Elsevier, IEEE, ACM](https://ieeexplore.ieee.org/)
8. [Smart Cities Mission – Government of India](https://smartcities.gov.in)

Additional academic and open data references are listed in the project report.

---

## Contributors

- **Soumin Mujumdar** – PRN: 22070122190  
- **Shreyas Patil** – PRN: 22070122203  
- **Vidhi Binwal** – PRN: 22070122249  
- **Soham Wandkar** – PRN: 23070122513

Project completed as part of TY-CS-C DSBI Course, Academic Year 2024–2025.
