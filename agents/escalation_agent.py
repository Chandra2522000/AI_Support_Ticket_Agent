
def check_escalation(priority, resolution_success=True):

    priority = priority.strip().lower()

    escalation_required = False
    reason = "AI can handle this ticket."

    if priority == "critical":
        escalation_required = True
        reason = "Critical priority requires immediate human review."

    elif priority == "high":
        escalation_required = True
        reason = "High priority ticket requires human review."

    elif not resolution_success:
        escalation_required = True
        reason = "AI could not resolve the customer's issue."

    return {
        "escalation_required": escalation_required,
        "reason": reason,
        "assigned_team": "Human Support Team" if escalation_required else "AI Support Agent"
    }


if __name__ == "__main__":

    test_priority = "High"

    result = check_escalation(test_priority)

    print("\nESCALATION ANALYSIS:\n")

    for key, value in result.items():
        print(f"{key}: {value}")
