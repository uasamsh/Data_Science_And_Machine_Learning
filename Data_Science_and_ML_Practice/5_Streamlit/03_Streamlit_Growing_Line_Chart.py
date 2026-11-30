from optparse import Values

from cycler import V
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import time

# Display the heading on the web page
'Growing Line Chart:'

# Create a 1x1 2D array with one random decimal number near 0 to start the chart
rows = np.random.randn(1, 1)

# Create an empty single-element container (placeholder) so the chart updates in one place instead of repeating 100 times
chart_placeholder = st.empty()

# Draw the initial 1-point line chart inside the empty placeholder
chart_placeholder.line_chart(rows)

# Run a loop 99 times (from 1 to 99) to add new data points live
for i in range(1, 100):
    # Take the last row (rows[-1:]) and add a small random decimal for smooth movement
    new_row = rows[-1:] + np.random.randn(1, 1)
    
    # Vertically stack (append) the new row directly below the existing rows
    rows = np.vstack([rows, new_row])
    
    # Replace the old chart inside the same placeholder with the updated data
    chart_placeholder.line_chart(rows)
    
    # Pause for 0.05 seconds between updates to create a smooth live animation
    time.sleep(0.05)


# Display the heading on the web page
'Matplotlib Line chart:'

# Generate an array of 10 random decimal numbers between 0 and 1
values = np.random.rand(10)

# Create a Matplotlib figure (frame) and axis (drawing area)
fig, ax = plt.subplots()

# Plot the line chart using the generated values
ax.plot(values)

# Display the Matplotlib chart inside the Streamlit app
st.pyplot(fig)