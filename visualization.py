import streamlit as st
import pandas as pd
st.title("File Upload & Visualization")
file=st.file_uploader("Upload",type="csv")
if file:
    df = pd.read_csv(file)

    # TV vs Sales
    df_tv = df[["TV Ad Budget ($)", "Sales ($)"]]
    st.write("Data Preview - TV")
    st.dataframe(df_tv)
    st.write("Line Chart - TV")
    st.line_chart(df_tv)

    # Radio vs Sales
    df_radio = df[["Radio Ad Budget ($)", "Sales ($)"]]
    st.write("Bar Chart - Radio")
    st.bar_chart(df_radio)

    print(df.columns)          
 








