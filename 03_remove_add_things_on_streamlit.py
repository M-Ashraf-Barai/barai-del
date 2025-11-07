import streamlit as st


# A1- REMOVE STREAMLIT'S DEFAULT MENU, HEADER, AND FOOTER
# A2- SEE PICS streamlit_1_a.jpg , streamlit_1_b.jpg , streamlit_1_c.jpg
hide_menu_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
"""
st.markdown(hide_menu_style, unsafe_allow_html=True)



# B1 - REMOVE STREAMLIT'S DEFAULT MENU, HEADER, AND FOOTER + ADD A CUSTOM STICKY FOOTER
# B2- SEE PIC streamlit_2.jpg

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
        © 2025 Barai – Built with ❤️ by <b>M-Ashraf-Barai</b>
    </div>
    """,
    unsafe_allow_html=True
)