# Simple KB Streamlit App - Requirements

## Functional Requirements

### Core Features
- **Knowledge Base Query Interface**: Simple text input for user questions
- **AWS Bedrock Knowledge Base Integration**: Connect to existing KB on AWS
- **Default Prompt Usage**: Use KB's default prompt configuration
- **Reference Display**: Show source references for answers
- **Local Development**: Run locally with AWS credentials

### User Interface
- Clean, minimal Streamlit interface
- Text input field for questions
- Display area for answers
- Reference section showing sources
- Basic error handling and loading states

## Technical Requirements

### Dependencies
- `streamlit` - Web app framework
- `boto3` - AWS SDK for Python
- `python-dotenv` - Environment variable management

### AWS Services
- **Amazon Bedrock**: Knowledge Base retrieval
- **AWS IAM**: Proper permissions for KB access

### Configuration
- AWS credentials (via AWS CLI, environment, or IAM role)
- Knowledge Base ID configuration via `.env` file
- AWS region configuration
- KB retrieval configuration (HYBRID search, 5 results)
- Model configuration (Claude 3.5 Sonnet with specific inference settings)

## Non-Functional Requirements

### Performance
- Response time under 10 seconds for typical queries
- Handle concurrent users (Streamlit's built-in capability)

### Security
- No hardcoded credentials
- Use AWS best practices for authentication
- Input validation for user queries

### Usability
- Intuitive single-page interface
- Clear feedback for loading states
- Error messages for failed queries
