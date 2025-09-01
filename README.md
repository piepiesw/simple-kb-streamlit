# Simple KB Streamlit App

A simple Streamlit application that queries AWS Bedrock Knowledge Bases with HYBRID search and reference display.

## Features

- Query AWS Bedrock Knowledge Bases
- HYBRID search with 5 results
- Claude 3.5 Sonnet model integration
- Source reference display
- Clean, minimal interface

## Setup

1. **Clone and navigate to the project:**
   ```bash
   cd simple-kb-streamlit
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your values:
   ```
   AWS_REGION=us-east-1
   KNOWLEDGE_BASE_ID=YOUR_KB_ID_HERE
   ```

4. **Configure AWS credentials** (choose one):
   - AWS CLI: `aws configure`
   - Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
   - IAM role (if running on EC2)

5. **Run the application:**
   ```bash
   streamlit run src/app.py
   ```

## Configuration

- `AWS_REGION`: AWS region where your Knowledge Base is located (default: us-east-1)
- `KNOWLEDGE_BASE_ID`: Your Knowledge Base ID (10 character alphanumeric)

## Requirements

- Python 3.8+
- AWS account with Bedrock access
- Existing Knowledge Base in AWS
- Proper IAM permissions for Bedrock

## AWS Permissions Required

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bedrock:InvokeModel",
                "bedrock:Retrieve"
            ],
            "Resource": "*"
        }
    ]
}
```

## Troubleshooting

- **Configuration error**: Check your `.env` file and KB ID format
- **AWS authentication**: Verify AWS credentials are configured
- **No results**: Ensure your Knowledge Base has indexed documents
- **Permission denied**: Check IAM permissions for Bedrock access
