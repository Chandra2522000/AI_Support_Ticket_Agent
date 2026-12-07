
import os
import sys
import json

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)


def classify_ticket(customer_message):

    message = customer_message.lower()

    # 1. Rule-based category classification

    billing_keywords = [
        "payment", "refund", "deducted", "transaction",
        "charged", "billing", "invoice", "double payment",
        "twice", "money"
    ]

    account_keywords = [
        "password", "login", "log in", "account",
        "email address", "locked account", "sign in"
    ]

    technical_keywords = [
        "crash", "error", "bug", "slow", "not working",
        "application", "website", "loading"
    ]

    delivery_keywords = [
        "delivery", "shipping", "shipment",
        "order not received", "delayed order"
    ]

    if any(word in message for word in billing_keywords):
        category = "Billing"

    elif any(word in message for word in delivery_keywords):
        category = "Delivery"

    elif any(word in message for word in technical_keywords):
        category = "Technical"

    elif any(word in message for word in account_keywords):
        category = "Account"

    else:
        category = None

    # 2. Rule-based priority classification

    critical_keywords = [
        "deducted twice", "charged twice",
        "double payment", "duplicate payment",
        "money stolen", "fraud", "unauthorized payment"
    ]

    high_keywords = [
        "cannot log in", "cannot login",
        "account locked", "password reset",
        "not received", "payment failed"
    ]

    if any(word in message for word in critical_keywords):
        priority = "Critical"

    elif any(word in message for word in high_keywords):
        priority = "High"

    elif category in ["Billing", "Technical"]:
        priority = "High"

    elif category == "Delivery":
        priority = "High"

    elif category == "Account":
        priority = "Medium"

    else:
        priority = None

    # 3. Use AI for unclear classifications

    if category is None or priority is None:

        prompt = f"""
Classify this customer support ticket.

Category options: Account, Billing, Technical, Delivery, General.
Priority options: Low, Medium, High, Critical.

Return only valid JSON:
{{
    "category": "General",
    "priority": "Medium",
    "reason": "Brief explanation."
}}

Customer message: {customer_message}
"""

        response = llm.invoke(prompt)

        try:
            ai_result = json.loads(response.content)

            valid_categories = [
                "Account", "Billing", "Technical",
                "Delivery", "General"
            ]

            valid_priorities = [
                "Low", "Medium", "High", "Critical"
            ]

            if category is None:
                category = ai_result.get("category", "General")

                if category not in valid_categories:
                    category = "General"

            if priority is None:
                priority = ai_result.get("priority", "Medium")

                if priority not in valid_priorities:
                    priority = "Medium"

            reason = ai_result.get(
                "reason",
                "Classified based on the customer message."
            )

        except (json.JSONDecodeError, TypeError):
            category = category or "General"
            priority = priority or "Medium"
            reason = "Classified using available keyword rules."

    else:
        reason = (
            f"Identified as a {category} issue "
            f"based on the customer's message."
        )

    return {
        "category": category,
        "priority": priority,
        "reason": reason
    }


if __name__ == "__main__":

    test_messages = [
        "I forgot my password and cannot log in.",
        "My payment was deducted twice for the same order. Please help me get a refund."
    ]

    for test_message in test_messages:

        result = classify_ticket(test_message)

        print("\nCUSTOMER MESSAGE:")
        print(test_message)

        print("\nCLASSIFICATION RESULT:")
        print(json.dumps(result, indent=4))

        print("-" * 50)
