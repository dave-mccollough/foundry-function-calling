# Function Calling from Scratch with Microsoft Foundry and Python

This Python sample uses Azure OpenAI function calling to look up the status of a mock support ticket.

## Quick start

- With uv installed, create a local .env file alongside main.py using your Foundry deployment details. Keep .env out of Git.
- AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/openai/v1/
- AZURE_OPENAI_API_KEY=your-api-key
- AZURE_OPENAI_DEPLOYMENT=gpt-5.4-mini
- Run the app from the project folder
  - `uv run main.py`
- At the prompt, try asking “What's the status of ticket INC1042?”

- For a complete guide, check out my blog post on [Function Calling from Scratch with Microsoft Foundry and Python](https://davemccollough.com/2026/12/18/function-calling-from-scratch-with-microsoft-foundry-and-python/).
