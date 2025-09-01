import os
import re

def validate_kb_id(kb_id: str) -> bool:
    """Validate Knowledge Base ID format"""
    if not kb_id:
        return False
    # KB ID should be alphanumeric, typically 10 characters
    return bool(re.match(r'^[A-Z0-9]{10}$', kb_id))

def validate_query(query: str) -> bool:
    """Validate user query"""
    if not query or not query.strip():
        return False
    if len(query.strip()) < 3:
        return False
    return True

def get_env_config():
    """Get and validate environment configuration"""
    config = {
        'aws_region': os.getenv('AWS_REGION', 'us-east-1'),
        'kb_id': os.getenv('KNOWLEDGE_BASE_ID')
    }
    
    if not config['kb_id']:
        raise ValueError("KNOWLEDGE_BASE_ID environment variable is required")
    
    if not validate_kb_id(config['kb_id']):
        raise ValueError("Invalid KNOWLEDGE_BASE_ID format")
    
    return config
