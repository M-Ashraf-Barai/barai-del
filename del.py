# import requests
# import streamlit as st

# response = requests.get("http://localhost:8000/get_name")
# if response.status_code == 200:
#     st.write(f"Backend Response: {response.json()}")

# import hypercorn.asyncio
# from hypercorn.config import Config
# import asyncio
# from delback import app

# config = Config()
# config.bind = ["0.0.0.0:8000"]
# asyncio.run(hypercorn.asyncio.serve(app, config))

import threading
import time
import requests
import streamlit as st
import uvicorn
from delback import app  # Import your FastAPI app
st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;} /* Hide hamburger menu */
    header {visibility: hidden;}    /* Hide Streamlit header */
    footer {visibility: hidden;}    /* Hide default footer */

    /* Custom sticky footer */
    .custom-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        color: gray;
        border-top: 1px solid #ddd;
        z-index: 9999;
    }
    </style>

    <div class="custom-footer">
        © 2025 Barai del – 📸 Built by <b>M-Ashraf-Barai</b>
    </div>
    """,
    unsafe_allow_html=True
)

# Function to run the FastAPI server in a background thread
def run_backend():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")


# Start backend server in the background (thread)
backend_thread = threading.Thread(target=run_backend, daemon=True)
backend_thread.start()

# Wait a little for the server to start before making requests
time.sleep(2)

# Streamlit frontend UI
st.title("💡 Streamlit + FastAPI (Single File Runner)")

# Try fetching data from backend
try:
    response = requests.get("http://localhost:8000/get_name", timeout=5)
    if response.status_code == 200:
        data = response.json()
        st.success(f"Backend Response: {data}")
    else:
        st.error(f"Error: {response.status_code}")
except Exception as e:
    st.error(f"Backend not reachable: {e}")


