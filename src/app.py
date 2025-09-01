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
    submitted = st.form_submit_button("Submit Query", use_container_width=True)

if submitted and query:
    if not validate_query(query):
        st.warning("Please enter a valid question (at least 3 characters).")
    else:
        with st.spinner("Querying knowledge base..."):
            try:
                # Query KB
                response = query_knowledge_base(client, KB_ID, query)
                answer, references, citations = parse_kb_response(response)
                
                # Display answer with citations
                st.subheader("💡 Answer")
                
                # Highlight cited parts in the answer
                highlighted_answer = answer
                for i, citation in enumerate(citations):
                    cited_text = citation['generatedResponsePart']
                    ref_numbers = [str(idx + 1) for idx in citation['retrievedReferences']]
                    if cited_text and ref_numbers:
                        highlighted_text = f"**{cited_text}** `[{', '.join(ref_numbers)}]`"
                        highlighted_answer = highlighted_answer.replace(cited_text, highlighted_text)
                
                st.markdown(highlighted_answer)
                
                # Display citations info
                if citations:
                    st.subheader("🔗 Citations")
                    for i, citation in enumerate(citations):
                        if citation['generatedResponsePart']:
                            ref_nums = [str(idx + 1) for idx in citation['retrievedReferences']]
                            st.markdown(f"• *\"{citation['generatedResponsePart']}\"* → References [{', '.join(ref_nums)}]")
                
                # Display references
                if references:
                    st.subheader("📚 References")
                    for i, ref in enumerate(references, 1):
                        with st.expander(f"📄 Reference {i} - {ref['location'].split('/')[-1]}", expanded=False):
                            st.markdown(f"**📍 Source:** `{ref['location']}`")
                            st.markdown("**📝 Content:**")
                            st.text_area("", value=ref['content'], height=150, disabled=True, key=f"ref_{i}")
                else:
                    st.info("📭 No references found for this query.")
                    
            except Exception as e:
                st.error(f"Error querying knowledge base: {str(e)}")

elif submitted:
    st.warning("Please enter a question before submitting.")
