#!/usr/bin/env python
# coding: utf-8

# # Capstone 1: Enabling AI-Powered Business Intelligence for Organizations
# 
# ## Part 3: Streamlit UI
# 
# - **Name:** 
# - **Program:** Advanced Executive Program in Applied Generative AI
# - **Batch:** 
# - **Date:** 

# In[5]:


import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

CSV_FILE = "sales_data.csv"

st.set_page_config(page_title="Sales Insights Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv(CSV_FILE)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Week'] = df['Date'].dt.isocalendar().week
    return df

df = load_data()


# In[ ]:


# Sidebar filters
st.sidebar.header("Filters")

selected_year = st.sidebar.selectbox("Select Year", sorted(df['Year'].dropna().unique()))
selected_region = st.sidebar.selectbox("Select Region", ['All'] + sorted(df['Region'].dropna().unique()))
selected_product = st.sidebar.selectbox("Select Product", ['All'] + sorted(df['Product'].dropna().unique()))

filtered_df = df[df['Year'] == selected_year]
if selected_region != 'All':
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]
if selected_product != 'All':
    filtered_df = filtered_df[filtered_df['Product'] == selected_product]


# In[ ]:


# KPI metrics at a glance
total_sales = filtered_df['Sales'].sum()
avg_satisfaction = filtered_df['Customer_Satisfaction'].mean()
avg_age = filtered_df['Customer_Age'].mean()

col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Sales", f"{total_sales:,.0f}")
col2.metric("😊 Avg Satisfaction", f"{avg_satisfaction:.2f}")
col3.metric("👥 Avg Customer Age", f"{avg_age:.0f}")


# In[ ]:


# Tabs for visual sections
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Sales Trends",
    "🏷️ Product Performance",
    "🌍 Regional Analysis",
    "👥 Customer Demographics"
])


# In[ ]:


# Sales Trend
with tab1:
    st.subheader("Sales Trends Over Time")
    monthly_sales = filtered_df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()
    monthly_sales['Period'] = pd.to_datetime(monthly_sales['Year'].astype(str) + '-' + monthly_sales['Month'].astype(str))
    
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=monthly_sales, x='Period', y='Sales', marker='o', ax=ax)
    ax.set_title('Monthly Sales Trend')
    st.pyplot(fig)


# In[ ]:


# Product performance
with tab2:
    st.subheader("Product Performance Comparison")
    product_sales = filtered_df.groupby('Product')['Sales'].sum().sort_values(ascending=False).reset_index()
    
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(data=product_sales, x='Sales', y='Product', palette='coolwarm', ax=ax)
    ax.set_title('Total Sales by Product')
    st.pyplot(fig)


# In[ ]:


# Regional analysis
with tab3:
    st.subheader("Regional Sales & Satisfaction")
    region_sales = filtered_df.groupby('Region')['Sales'].sum().reset_index()
    region_satisfaction = filtered_df.groupby('Region')['Customer_Satisfaction'].mean().reset_index()

    fig, ax1 = plt.subplots(figsize=(8, 4))
    sns.barplot(data=region_sales, x='Region', y='Sales', ax=ax1, color='skyblue')
    ax1.set_ylabel('Sales')

    ax2 = ax1.twinx()
    sns.lineplot(data=region_satisfaction, x='Region', y='Customer_Satisfaction', ax=ax2, color='red', marker='o')
    ax2.set_ylabel('Avg Satisfaction')

    plt.title('Regional Performance')
    st.pyplot(fig)


# In[ ]:


# Customer Demographics
with tab4:
    st.subheader("Customer Demographics and Segmentation")

    col1, col2 = st.columns(2)
    
    with col1:
        fig, ax = plt.subplots()
        sns.histplot(filtered_df['Customer_Age'], bins=10, kde=True, color='teal', ax=ax)
        ax.set_title('Customer Age Distribution')
        st.pyplot(fig)
    
    with col2:
        gender_sales = filtered_df.groupby('Customer_Gender')['Sales'].sum().reset_index()
        fig, ax = plt.subplots()
        sns.barplot(data=gender_sales, x='Customer_Gender', y='Sales', palette='pastel', ax=ax)
        ax.set_title('Sales by Gender')
        st.pyplot(fig)


# #### Run dashboard
# ##### streamlit run app.py
# ##### http://localhost:8501
# 
# Interactive dashboard:
# - Sidebar filters for year, region and product
# - KPI cards summarizing performance
# - Four tabs with plots
# - All charts update automatically based on filters

# In[ ]:




