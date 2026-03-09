import streamlit as st

# Setup the page
st.set_page_config(page_title="Letter Automator", layout="centered")

st.title("✉️ Acquisition Letter Automator")
st.markdown("Enter the target company details below to auto-generate a personalized acquisition letter.")

# Section 1: Inputs
st.subheader("1. Input Data Sources")
col1, col2 = st.columns(2)
with col1:
    company_name = st.text_input("Company Name (for Zefix lookup)", placeholder="e.g., Meier Reinigung AG")
with col2:
    company_url = st.text_input("Company Website (for AI scraping)", placeholder="https://...")

# The Trigger
if st.button("Fetch & Analyze Data", type="primary"):
    # This simulates the loading state
    st.session_state['data_fetched'] = True
    st.success("Successfully fetched data from Zefix API and analyzed the website text!")

# Section 2: Review (Only shows after fetching)
if st.session_state.get('data_fetched'):
    st.divider()
    st.subheader("2. Review & Edit Extracted Data")
    st.markdown("*(Please review the AI-generated content and Zefix data before creating the letter)*")
    
    # Mock data populated into editable fields
    owner = st.text_input("Owner / Managing Director (from Zefix)", value="Thomas Meier")
    address = st.text_area("Registered Address (from Zefix)", value="Musterstrasse 12\n8001 Zürich")
    
    st.markdown("**AI-Generated Compliments (from Website):**")
    compliment_1 = st.text_area("Compliment 1 (History)", value="We were highly impressed by your steady growth and commitment to the local community since your founding in 2012.")
    compliment_2 = st.text_area("Compliment 2 (Services)", value="Your recent transition to 100% eco-friendly cleaning products highlights a forward-thinking approach that stands out in the industry.")
    
    # Section 3: Generation
    st.divider()
    st.subheader("3. Generate Document")
    if st.button("Generate Ready-to-Send .DOCX"):
        st.balloons()
        st.success("Letter successfully generated! [Click here to download Meier_Reinigung_AG_Letter.docx]")