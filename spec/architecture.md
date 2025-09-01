# Simple KB Streamlit App - Architecture

## System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   Streamlit     │    │   AWS Bedrock    │    │   Knowledge Base    │
│   Frontend      │───▶│   Runtime        │───▶│   (Pre-existing)    │
│                 │    │                  │    │                     │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
         │                       │                        │
         │                       │                        │
         ▼                       ▼                        ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   User Input    │    │   boto3 Client   │    │   Vector Store      │
│   Processing    │    │   (bedrock-agent-│    │   + Documents       │
│                 │    │    runtime)      │    │                     │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
```

## Component Details

### Frontend Layer (Streamlit)
- **Main App**: Single page application
- **Input Component**: Text area for user questions
- **Display Component**: Answer and reference display
- **State Management**: Session state for conversation history

### Business Logic Layer
- **Query Handler**: Process user input and format for KB
- **Response Parser**: Extract answer and references from KB response
- **Error Handler**: Manage AWS API errors and timeouts

### Integration Layer
- **AWS Client**: boto3 bedrock-agent-runtime client
- **Authentication**: AWS credentials via standard chain
- **Configuration**: Environment-based KB ID and region setup
- **KB Options**: HYBRID search with 5 results, Claude 3.5 Sonnet model
- **Inference Config**: Temperature 0, TopP 1, MaxTokens 2048

## Data Flow

1. **User Input**: User enters question in Streamlit interface
2. **Query Processing**: App validates and formats the query
3. **KB Request**: Send query to AWS Bedrock Knowledge Base via boto3
4. **Response Processing**: Parse KB response for answer and references
5. **Display**: Show formatted answer and source references to user

## File Structure

```
simple-kb-streamlit/
├── spec/
│   ├── requirements.md
│   ├── architecture.md
│   └── tasks.md
├── src/
│   ├── app.py              # Main Streamlit application
│   ├── kb_client.py        # AWS KB integration
│   └── utils.py            # Helper functions
├── .env                    # Environment variables (KB_ID, AWS_REGION)
├── .env.example            # Environment variables template
├── requirements.txt        # Python dependencies
└── README.md              # Setup and usage instructions
```
