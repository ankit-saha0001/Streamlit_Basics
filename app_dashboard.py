import streamlit as st

## Title +Description
st.title("Simple Sales Dashboard")
st.write("Monthly sales will be projected with the help of bar chart to showing the progress we made.")

## Dictionary for monthly sales
sales={'January':1200,'February':1500,'March':900,'April':2000}

## Selectbox with months
month=st.selectbox("Select the month whose sales you want to know",['January','February','March','April'])

## Displaying the selected month sales:
st.metric(label=f"The sales for {month}", value= sales[month])

## Displaying bar chart
st.bar_chart(list(sales.values()))