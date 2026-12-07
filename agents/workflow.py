
import os
import sys
from typing import TypedDict

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langgraph.graph import StateGraph, START, END

from agents.ticket_classifier import classify_ticket
from agents.research_agent import get_research_results
from agents.resolution_agent import generate_resolution
from agents.response_agent import generate_customer_response
from agents.escalation_agent import check_escalation


# Shared workflow state
class TicketState(TypedDict, total=False):
    customer_message: str
    category: str
    priority: str
    reason: str
    research_context: str
    resolution: str
    customer_response: str
    escalation_required: bool
    escalation_reason: str
    assigned_team: str


# Agent 1: Ticket Classification
def classification_node(state: TicketState):

    print("\n--- TICKET CLASSIFICATION AGENT ---")

    result = classify_ticket(state["customer_message"])

    return {
        "category": result["category"],
        "priority": result["priority"],
        "reason": result["reason"]
    }


# Agent 2: Knowledge Base Research
def research_node(state: TicketState):

    print("\n--- RESEARCH AGENT ---")

    context = get_research_results(
        state["customer_message"]
    )

    return {
        "research_context": context
    }


# Agent 3: Resolution Generation
def resolution_node(state: TicketState):

    print("\n--- RESOLUTION AGENT ---")

    resolution = generate_resolution(
        state["customer_message"],
        state["category"],
        state["priority"],
        state["research_context"]
    )

    return {
        "resolution": resolution
    }


# Agent 4: Customer Response Generation
def response_node(state: TicketState):

    print("\n--- CUSTOMER RESPONSE AGENT ---")

    response = generate_customer_response(
        state["customer_message"],
        state["resolution"]
    )

    return {
        "customer_response": response
    }


# Agent 5: Human Escalation
def escalation_node(state: TicketState):

    print("\n--- ESCALATION AGENT ---")

    result = check_escalation(
        state["priority"],
        resolution_success=True
    )

    return {
        "escalation_required": result["escalation_required"],
        "escalation_reason": result["reason"],
        "assigned_team": result["assigned_team"]
    }


# Build LangGraph Workflow
workflow = StateGraph(TicketState)

workflow.add_node("classification", classification_node)
workflow.add_node("research", research_node)
workflow.add_node("resolution", resolution_node)
workflow.add_node("response", response_node)
workflow.add_node("escalation", escalation_node)

workflow.add_edge(START, "classification")
workflow.add_edge("classification", "research")
workflow.add_edge("research", "resolution")
workflow.add_edge("resolution", "response")
workflow.add_edge("response", "escalation")
workflow.add_edge("escalation", END)

app = workflow.compile()


# Run Complete Workflow
if __name__ == "__main__":

    ticket = {
        "customer_message": (
            "My payment was deducted twice for the same order. "
            "Please help me get a refund."
        )
    }

    result = app.invoke(ticket)

    print("\n\n========== FINAL TICKET RESULT ==========")

    print("\nCategory:", result["category"])
    print("Priority:", result["priority"])
    print("Reason:", result["reason"])

    print("\nRecommended Resolution:\n")
    print(result["resolution"])

    print("\nCustomer Response:\n")
    print(result["customer_response"])

    print("\nEscalation Required:", result["escalation_required"])
    print("Escalation Reason:", result["escalation_reason"])
    print("Assigned Team:", result["assigned_team"])
