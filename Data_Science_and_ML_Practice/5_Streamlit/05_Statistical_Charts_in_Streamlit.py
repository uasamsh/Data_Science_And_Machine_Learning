

import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris

# Load the built-in Iris dataset directly as a Pandas DataFrame
data = sns.load_dataset('iris')

# Create a Matplotlib figure and draw a 20-bin histogram using Seaborn
fig, ax = plt.subplots()
sns.histplot(data=data, bins=20, ax=ax)

# Display the Seaborn histogram inside the Streamlit app
st.pyplot(fig)


# create the boxplot on the iris dataset

fig = plt.figure()
sns.boxplot(data)
st.pyplot(fig)


# create the scatterplot on the iris dataset

fig = plt.figure()
sns.scatterplot(data = data)
st.pyplot(fig)