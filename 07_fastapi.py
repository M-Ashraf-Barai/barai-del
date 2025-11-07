import requests
import streamlit as st

response = requests.get("http://localhost:8000/get_name")
if response.status_code == 200:
    print(response.json())  # Expected output: {'name': 'Ashraf'}
    st.write(f"Backend Response: {response.json()}")