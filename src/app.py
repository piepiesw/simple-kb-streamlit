import streamlit as st
import os
from dotenv import load_dotenv
from kb_client import create_kb_client, query_knowledge_base, parse_kb_response
from utils import validate_query, get_env_config

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Knowledge Base Query",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Knowledge Base Query")

# Configuration
try:
    config = get_env_config()
    AWS_REGION = config['aws_region']
    KB_ID = config['kb_id']
except ValueError as e:
    st.error(f"Configuration error: {str(e)}")
    st.stop()

# Initialize client
@st.cache_resource
def get_client():
    return create_kb_client(AWS_REGION)

try:
    client = get_client()
except Exception as e:
    st.error(f"Failed to initialize AWS client: {str(e)}")
    st.stop()

# Input form
with st.form("query_form"):
    query = st.text_area("Enter your question:", height=100, placeholder="Ask anything about your knowledge base...")
    submitted = st.form_submit_button("Submit Query")

if submitted and query:
    if not validate_query(query):
        st.warning("Please enter a valid question (at least 3 characters).")
    else:
        with st.spinner("Querying knowledge base..."):
            try:
                # Query KB
                response = query_knowledge_base(client, KB_ID, query)
                answer, references = parse_kb_response(response)
                
                # Display answer
                st.subheader("Answer")
                st.write(answer)
                
                # Display references
                if references:
                    st.subheader("References")
                    for i, ref in enumerate(references, 1):
                        with st.expander(f"Reference {i}"):
                            st.write(f"**Source:** {ref['location']}")
                            st.write(f"**Content:** {ref['content'][:500]}...")
                else:
                    st.info("No references found for this query.")
                    
            except Exception as e:
                st.error(f"Error querying knowledge base: {str(e)}")

elif submitted:
    st.warning("Please enter a question before submitting.")
