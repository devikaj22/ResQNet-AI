import streamlit as st
import pandas as pd

st.title("📋 Emergency History")

data = {

"Incident ID":[1001,1002],

"Vehicle":[
"TN09AB1234",
"TN22CD5678"
],

"Hospital":[
"Apollo",
"Government Hospital"
],

"Status":[
"Completed",
"Completed"
]

}

df = pd.DataFrame(data)

st.dataframe(df)