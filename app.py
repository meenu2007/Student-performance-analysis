import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Student Performance Analysis")
data = pd.read_csv("student-por.csv", sep=";")

st.write("649 real student records (UCI dataset)")

factor = st.selectbox("Factor", ["studytime", "failures", "absences"])
avg = data.groupby(factor)["G3"].mean()

fig, ax = plt.subplots()
avg.plot(kind="bar", ax=ax)
ax.set_ylabel("Average final grade (out of 20)")
st.pyplot(fig)

st.dataframe(data.head(20))
