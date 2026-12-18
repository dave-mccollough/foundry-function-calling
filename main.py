import json
import os

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Retrieve deployment information
endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

# Normalize the endpoint so it works whether you copy the base resource URL
# or the full Responses URL from Microsoft Foundry.
endpoint = endpoint.rstrip("/").removesuffix("/responses")
if not endpoint.endswith("/openai/v1"):
    endpoint += "/openai/v1"

# Initialize the OpenAI client
client = OpenAI(
    base_url=endpoint,
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
)

# Sample support ticket data
tickets = {    
    "INC1042": {        
        "issue": "Unable to connect to VPN",        
        "status": "Pending",        
        "notes": "Waiting for the user to confirm VPN access is working."    
        },    
    "INC1043": {        
        "issue": "Unable to access email",        
        "status": "In Progress",        
        "notes": "Assigned to the messaging team for investigation."    
        },    
    "INC1044": {        
        "issue": "Password reset",        
        "status": "Resolved",        
        "notes": "Password successfully reset."    
    }
}

# Retrieve the status of a support ticket
def get_ticket_status(ticket_id: str) -> dict:    
    ticket_id = ticket_id.strip().upper()    
    
    if ticket_id in tickets:        
        return tickets[ticket_id]    
        
    return {"error": "Ticket not found."}

# print(json.dumps(get_ticket_status("INC1042"), indent=4))

# Define the tools available to the model
tools = [    
    {        
        "type": "function",        
        "name": "get_ticket_status",        
        "description": "Retrieve the current status of a support ticket.",        
        "parameters": {            
            "type": "object",            
            "properties": {                
                "ticket_id": {                    
                    "type": "string",                    
                    "description": "The support ticket ID, e.g. INC1042"                
                  }            
              },            
              "required": ["ticket_id"],            
              "additionalProperties": False        
          },        
          "strict": True    
      }
]

# Define the user's question
# user_input = "What's the status of ticket INC1042?"
user_input = input("How can I help you today? ")

# Send the request to the model
response = client.responses.create(    
    model=deployment,    
    input=user_input,    
    tools=tools
)

# Display any requested function calls
# for item in response.output:    
#     if item.type == "function_call":        
#         print(f"Function: {item.name}")        
#         print(f"Arguments: {item.arguments}")        
#         print(f"Call ID: {item.call_id}")

# Store the results of any function calls
tool_outputs = []

# Process function calls
for item in response.output:
    if item.type == "function_call":
        if item.name == "get_ticket_status":

            # Parse the function arguments
            arguments = json.loads(item.arguments)

            # Execute the function
            result = get_ticket_status(arguments["ticket_id"])

            # Display the function result
            print(f"Function: {item.name}")
            print(f"Arguments: {item.arguments}")
            print(f"Result: {result}")

            # Prepare the result for the model
            tool_outputs.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            })

# Send the function results back to the model
if tool_outputs:
    final_response = client.responses.create(
        model=deployment,
        previous_response_id=response.id,
        input=tool_outputs
    )

    print("\nAssistant:")
    print(final_response.output_text)

else:
    print("\nAssistant:")
    print(response.output_text)