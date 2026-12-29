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
    }
}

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


print(lookup_order_status("Order122"))
print(lookup_order_status("Order999"))