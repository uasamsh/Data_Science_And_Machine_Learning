import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import time

# 1. Streamlit Grouped Bar Chart

# Display heading for the Streamlit grouped bar chart
'Streamlit Grouped Bar Chart:'

# Create a DataFrame with animals as the index and height/weight as columns
df = pd.DataFrame({
    'height': [30, 150, 80, 60],
    'weight': [5, 400, 40, 50]
}, index=['cat', 'cow', 'dog', 'goat'])

# Plot a side-by-side (grouped) bar chart directly using Streamlit
st.bar_chart(df, stack=False, color=['#FF0000', '#FFA500'])


# OR Compare with ....>
# 2. Matplotlib Grouped Bar Chart

# Display heading for the Matplotlib grouped bar chart
'Matplotlib Grouped Bar Chart:'

# Create a DataFrame with animals as the index and height/weight as columns
df = pd.DataFrame({
    'height': [30, 150, 80, 60],
    'weight': [5, 400, 40, 50]
}, index=['cat', 'cow', 'dog', 'goat'])

# Create a Matplotlib figure and axis, then draw the grouped bar chart
fig, ax = plt.subplots()
# Plot a side-by-side (grouped) bar chart with horizontal x-axis labels (rot=0 keeps labels straight)
df.plot(kind='bar', ax=ax, color=['red', 'orange'], rot=0)

# Render the Matplotlib chart inside the Streamlit app
st.pyplot(fig)


# Display heading for the Matplotlib pie chart
'Matplotlib Pie Chart:'

# Create a Matplotlib figure and axis, then draw the pie chart directly from the DataFrame
fig, ax = plt.subplots()
df['height'].plot(kind='pie', ax=ax, autopct='%1.1f%%', explode=[0.2, 0.1, 0.1, 0.1], shadow=True, ylabel='')

# Render the Matplotlib pie chart inside the Streamlit app
st.pyplot(fig)