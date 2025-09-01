import boto3
from typing import Tuple, List, Dict, Any

def create_kb_client(region_name: str):
    """Create Bedrock Agent Runtime client"""
    return boto3.client('bedrock-agent-runtime', region_name=region_name)

def get_kb_configuration(kb_id: str) -> Dict[str, Any]:
    """Get Knowledge Base configuration with HYBRID search"""
    return {
        "type": "KNOWLEDGE_BASE",
        "knowledgeBaseConfiguration": {
            "knowledgeBaseId": kb_id,
            "modelArn": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
            "retrievalConfiguration": {
                "vectorSearchConfiguration": {
                    "overrideSearchType": "HYBRID",
                    "numberOfResults": 5
                }
            },
            "generationConfiguration": {
                "inferenceConfig": {
                    "textInferenceConfig": {
                        "temperature": 0,
                        "topP": 1,
                        "maxTokens": 2048,
                        "stopSequences": ["\nObservation"]
                    }
                }
            },
            "orchestrationConfiguration": {
                "queryTransformationConfiguration": {
                    "type": "QUERY_DECOMPOSITION"
                }
            }
        }
    }

def query_knowledge_base(client, kb_id: str, query: str) -> Dict[str, Any]:
    """Query the Knowledge Base"""
    try:
        response = client.retrieve_and_generate(
            input={'text': query},
            retrieveAndGenerateConfiguration=get_kb_configuration(kb_id)
        )
        return response
    except Exception as e:
        raise Exception(f"KB query failed: {str(e)}")

def parse_kb_response(response: Dict[str, Any]) -> Tuple[str, List[Dict[str, str]], List[Dict[str, Any]]]:
    """Parse KB response to extract answer, references, and citations"""
    try:
        answer = response['output']['text']
        
        references = []
        citations = []
        
        if 'citations' in response:
            for citation in response['citations']:
                # Extract citation info (which part of answer references which source)
                citation_info = {
                    'generatedResponsePart': citation.get('generatedResponsePart', {}).get('textResponsePart', {}).get('text', ''),
                    'span_start': citation.get('generatedResponsePart', {}).get('textResponsePart', {}).get('span', {}).get('start', 0),
                    'span_end': citation.get('generatedResponsePart', {}).get('textResponsePart', {}).get('span', {}).get('end', 0),
                    'retrievedReferences': []
                }
                
                for ref in citation.get('retrievedReferences', []):
                    ref_info = {
                        'content': ref.get('content', {}).get('text', ''),
                        'location': ref.get('location', {}).get('s3Location', {}).get('uri', 'Unknown source')
                    }
                    references.append(ref_info)
                    citation_info['retrievedReferences'].append(len(references) - 1)  # Reference index
                
                citations.append(citation_info)
        
        return answer, references, citations
    except KeyError as e:
        raise Exception(f"Failed to parse response: {str(e)}")
