# TicketPilot

A Python-based AI order lookup assistant powered by Google's Gemini API and function calling.

TicketPilot allows customers to ask questions about their orders in natural language. Gemini identifies when an order lookup is required, calls a Python function, receives the order details, and generates a customer-friendly response.

## Features

- Natural-language order queries.
- Gemini function calling with structured arguments.
- Python-based order lookup.
- Mock order database containing sample customer orders.
- Handles unknown order IDs.
- Keeps API credentials in environment variables.

## Tech stack

- Python
- Google Gemini API
- Google Gen AI Python SDK
- python-dotenv

## Project structure

```text
TicketPilot/
├── Module-1/
│   ├── main.py
│   ├── .env
│   ├── .gitignore
│   └── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Hem43-ops/Ticektpilot.git
cd Ticektpilot
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r Module-1/requirements.txt
```

## API configuration

Create a `.env` file inside the `Module-1` directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

Never upload your `.env` file or expose your API key publicly.

## Run the application

```bash
cd Module-1
python main.py
```

Enter a customer query when prompted.

Example:

```text
Customer: What's the status of order122?
```

Expected output:

```text
Function name: lookup_order_status
Arguments: {'order_id': 'order122'}

Python Function Result:
{
    'order_id': 'order122',
    'customer_name': 'Ashok Yadav',
    'order_status': 'shipped',
    'product_name': 'USB-C Type Cable'
}

TicketPilot: Order ID order122 for Ashok Yadav
(Product: USB-C Type Cable) is currently shipped.
```

## How it works

1. The customer submits a natural-language query.
2. Gemini determines whether the order lookup function is needed.
3. Gemini generates a structured function call with the order ID.
4. Python executes the `lookup_order_status()` function.
5. The function returns the matching order details.
6. The result is sent back to Gemini.
7. Gemini generates a natural-language response for the customer.

## Sample test cases

| Customer query | Expected result |
|---|---|
| What's the status of order122? | Shipped |
| Check order126 | Delivered |
| Find order123 | Processing |
| What's the status of order999? | Order not found |

## Current limitations

- Uses a mock order database.
- Supports order lookup only.
- Requires an active Gemini API connection.
- Does not currently connect to a real e-commerce database.

## Learning objectives

This project explores:

- LLM function calling.
- Tool declaration and JSON schemas.
- Executing model-requested Python functions.
- Passing tool results back to an LLM.
- Environment variable and API key management.

## Author

**Hem Kumar Pandey**

- GitHub: [Hem43-ops](https://github.com/Hem43-ops)
- LinkedIn: [Hem Pandey](https://www.linkedin.com/in/hem-pandey-749424257/)

---

Built as part of the SkillMe AI Engineer Internship, Week 1 task.
