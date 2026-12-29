from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

client=genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


lookup_order_tool={
    "name":"lookup_order_status",
    "description":"Find the current status and details of a customer order using its order ID.",
    "parameters":{
        "type":"OBJECT",
        "properties":{
            "order_id":{
                "type":"STRING",
                "description":"The unique ID of the customer's order."
            }
        },
        "required":["order_id"]
    },
}

function=types.FunctionDeclaration(
    name=lookup_order_tool["name"],
    description=lookup_order_tool["description"],
    parameters_json_schema=lookup_order_tool["parameters"]
)
tool=types.Tool(function_declarations=[function])

response=client.models.generate_content(
    model='gemini-3.6-flash',
    contents="check the status of order order122",
    config={
         "tools": [tool]
    }
)
print(response)

candidate=response.candidates[0]

parts=candidate.content.parts

for part in parts:
    if part.function_call:
        function_name=part.function_call.name
        arguments=part.function_call.args

        print("function name:", function_name)
        print("Arguements:",arguments)

        if function_name == "lookup_order_status":
            function_result = lookup_order_status(**arguments)

            print("Function result:", function_result)


order_details={
    "order122":{
    "customer_name":"Ashok yadav",
    "order_status":"shipped",
    "product_name":"USB C-Type"
    },

    "order123":{
        "customer_name":"Vijay Diwedi",
        "order_status":"processing",
        "product_name":"Monitor 16*12, Hp"
    },
    "order124":{
        "customer_name":"Vijay Diwedi",
        "order_status":"processing",
        "product_name":"Dual sim phone"
    },

    "order125":{
        "customer_name":"Vijay Diwedi",
        "order_status":"shipped",
        "product_name":"Tv 16*12, portonics"

    },


    "order126":{
        "customer_name": "Rahul Sharma",
        "order_status": "delivered",
        "product_name": "Wireless Mouse"
    }

}

def lookup_order_status(order_id):
   
    if order_id in order_details:
        return order_details[order_id]

    else:
        return {"error":"Order not found"}


print(lookup_order_status("order122"))
print(lookup_order_status("order999"))