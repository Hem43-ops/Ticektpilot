import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)


order_details = {
    "order122": {
        "customer_name": "Ashok Yadav",
        "order_status": "shipped",
        "product_name": "USB-C Type Cable",
    },
    "order123": {
        "customer_name": "Vijay Diwedi",
        "order_status": "processing",
        "product_name": "HP Monitor",
    },
    "order124": {
        "customer_name": "Vijay Diwedi",
        "order_status": "processing",
        "product_name": "Dual SIM Phone",
    },
    "order125": {
        "customer_name": "Vijay Diwedi",
        "order_status": "shipped",
        "product_name": "Portronics TV",
    },
    "order126": {
        "customer_name": "Rahul Sharma",
        "order_status": "delivered",
        "product_name": "Wireless Mouse",
    },
}


def lookup_order_status(order_id: str) -> dict:
    order = order_details.get(order_id)

    if order:
        return {
            "order_id": order_id,
            **order,
        }

    return {
        "order_id": order_id,
        "error": "Order not found",
    }

lookup_order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Find the current status and details of a customer order using its order ID.",
    parameters_json_schema={
        "type": "OBJECT",
        "properties": {
            "order_id": {
                "type": "STRING",
                "description": "The unique ID of the customer's order.",
            }
        },
        "required": ["order_id"],
    },
)

tool = types.Tool(function_declarations=[lookup_order_tool])

user_query = input("Customer: ")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=user_query,
    config=types.GenerateContentConfig(
        tools=[tool],
    ),
)

print("\n--- Raw Gemini Response ---")
print(response)

function_response_parts = []
function_called = False

for part in response.candidates[0].content.parts:
    if part.function_call:
        function_called = True

        function_name = part.function_call.name
        arguments = dict(part.function_call.args)

        print("\n--- Function Call ---")
        print("Function name:", function_name)
        print("Arguments:", arguments)

        if function_name == "lookup_order_status":
            function_result = lookup_order_status(**arguments)
        else:
            function_result = {"error": "Unknown function"}

        print("\n--- Python Function Result ---")
        print(function_result)

        function_response_parts.append(
            types.Part.from_function_response(
                name=function_name,
                response=function_result,
            )
        )

if function_called:
    final_response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_query)],
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=function_response_parts,
        ),
    ],
    config=types.GenerateContentConfig(
        tools=[tool],
    ),
)

    print("\n--- Final Gemini Answer ---")
    print("TicketPilot:", final_response.text)

else:
    print("\nTicketPilot:", response.text)