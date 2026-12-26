# Zippto: Quick-Commerce Data Analytics & Unit Economics

## Overview
An end-to-end data analytics project evaluating unit economics, operational costs, and A/B testing outcomes for a quick-commerce platform (Zippto). The goal is to identify profitability levers across orders, dark stores, and delivery riders.

## Live Demo
- **Interactive Dashboard:** [https://zippto-night-owl-na3ebkgqpfalcn3q7q9fu5.streamlit.app/]

## Key Features & Analysis
- **Unit Economics & Net Revenue:** Calculated net contribution margins after accounting for order value, discounts, and fulfillment costs.
- **Cost Allocation:** Modeled night-store operational expenses and rider payout structures to spot loss-making slots/zones.
- **Statistical Testing:** Conducted **Welch's t-test** using `SciPy` to evaluate A/B experiment results with statistical significance.
- **Interactive Dashboard:** Built with **Streamlit** for stakeholders to filter metrics, explore trends, and simulate scenarios.

## Tech Stack
- **Language:** Python
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Statistical Testing:** SciPy
- **Visualization & App:** Streamlit (and Matplotlib/Plotly if used)
- **Environment:** Jupyter Notebook
