import streamlit as st
import pandas as pd

st.title("Sales Summary Dashboard")
st.subheader("Interactive sales data filtered by category for quick insights")

sales_data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Webcam', 'Headphones'],
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Accessories', 'Electronics'],
    'Sales': [1200, 25, 75, 300, 50, 150]
}
df = pd.DataFrame(sales_data)

st.sidebar.header("Filter Options")
category_options = ['All'] + sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Choose Category", category_options)

if selected_category == 'All':
    filtered_data = df
else:
    filtered_data = df[df['Category'] == selected_category]

st.write(f"### Sales Data for: {selected_category}")
st.dataframe(filtered_data, use_container_width=True)

st.write("### Sales Trend")
st.line_chart(filtered_data.set_index('Product')['Sales'])