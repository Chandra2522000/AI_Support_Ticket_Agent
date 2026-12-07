
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)


def generate_resolution(customer_message, category, priority, research_context):

    prompt = f"""
You are an expert internal customer support resolution agent.

Analyze the customer's issue and prepare a practical resolution.

CUSTOMER MESSAGE:
{customer_message}

CATEGORY:
{category}

PRIORITY:
{priority}

KNOWLEDGE BASE:
{research_context}

STRICT RULES:
1. Use ONLY information provided in the knowledge base.
2. Focus only on the customer's actual problem.
3. Never suggest unrelated solutions.
4. Never invent company policies or procedures.
5. Do not write greetings or customer-facing messages.
6. Do not include example responses or reasoning.
7. If the knowledge base does not contain enough information,
   clearly state that human support assistance is required.

OUTPUT FORMAT:

Recommended Resolution:
1. [First actionable step]
2. [Second actionable step]
3. [Additional step if needed]

Additional Guidance:
[Relevant guidance from the knowledge base only]

Keep the response concise and professional.
Return only the resolution.
"""

    response = llm.invoke(prompt)

    return response.content.strip()


if __name__ == "__main__":

    customer_message = "I forgot my password and cannot log in."

    category = "Account"
    priority = "High"

    research_context = """
    Open the login page.
    Click Forgot Password.
    Enter the registered email address.
    Follow the password reset link.
    Create a new password.
    """

    resolution = generate_resolution(
        customer_message,
        category,
        priority,
        research_context
    )

    print("\nRECOMMENDED RESOLUTION:\n")
    print(resolution)
