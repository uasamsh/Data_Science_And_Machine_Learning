import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import time  

# Display a simple text message on the web app
st.write('Hello world')

# Define column names for the dataset
col_names = ['column1', 'column2', 'column3']

# Create a DataFrame with 30 rows and 3 columns of random integers (0 to 29)
data = pd.DataFrame(np.random.randint(30, size=(30, 3)), columns=col_names)

# Start with a single random data point
rows = np.random.randn(1, 1)

# Display heading and interactive line chart using Streamlit
'line graph:'
st.line_chart(data)

# Display heading and interactive bar chart using Streamlit
'bar graph:'
st.bar_chart(data)

# Define categories and values for the pie chart
animals = ['cat', 'cow', 'dog']
heights = [30, 150, 80]

# Display heading for the pie chart
'pie chart:'

# Create a Matplotlib figure and axis, then plot the pie chart
fig, ax = plt.subplots()
ax.pie(heights, labels=animals)

# Render the Matplotlib figure inside the Streamlit app
st.pyplot(fig)
