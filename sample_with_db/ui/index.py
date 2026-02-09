import streamlit as st
from db import init_db as dbConn

st.title("Database Initialization")
st.write("Click the button below to initialize the database and create the necessary tables.")


if st.button("Initialize Database"):
   dbConn.main()
   st.success("Database initialized and tables created successfully!")