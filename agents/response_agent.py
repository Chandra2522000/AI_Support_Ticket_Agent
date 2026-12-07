
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)


def generate_customer_response(customer_message, resolution):

    prompt = f"""
You are a professional customer support representative.

CUSTOMER ISSUE:
{customer_message}

APPROVED RESOLUTION:
{resolution}

Write a concise, friendly customer-facing response.

STRICT RULES:
1. Start with "Hello,"
2. Acknowledge the customer's actual issue.
3. Explain the approved resolution using simple language.
4. Include clear and actionable steps.
5. Use only information from the approved resolution.
6. Never claim that you verified, checked, processed,
   refunded, or changed anything unless the resolution
   explicitly confirms that action was completed.
7. If human support is recommended, clearly explain
   that the issue needs to be reviewed by the relevant team.
8. Never promise a refund or a specific resolution.
9. Do not invent policies, transaction details, or procedures.
10. Do not include internal reasoning.
11. Do not use placeholders.
12. Do not repeat information.
13. End by offering further assistance.

Return only the final customer message.
Keep it under 120 words.
"""

    response = llm.invoke(prompt)

    return response.content.strip()


if __name__ == "__main__":

    test_cases = [
        {
            "customer_message": "I forgot my password and cannot log in.",
            "resolution": """
            1. Go to the login page.
            2. Click Forgot Password.
            3. Enter the registered email address.
            4. Follow the password reset link.
            5. Create a new password.
            """
        },
        {
            "customer_message": "My payment was deducted twice for the same order. Please help me get a refund.",
            "resolution": """
            1. Verify the transaction history.
            2. Check whether both transactions were successful.
            3. Escalate confirmed duplicate payments to the billing team.
            4. Do not promise a refund before verification.
            """
        }
    ]

    for test in test_cases:

        customer_response = generate_customer_response(
            test["customer_message"],
            test["resolution"]
        )

        print("\nCUSTOMER RESPONSE:\n")
        print(customer_response)
        print("-" * 50)
