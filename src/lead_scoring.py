
def calculate_lead_score(urgency, budget_mentioned, requirements_complete):

    score = 0
    reasons = []

    # 1. Urgency score
    if urgency == "High":
        score += 40
        reasons.append("High urgency (+40)")

    elif urgency == "Medium":
        score += 25
        reasons.append("Medium urgency (+25)")

    else:
        reasons.append("Low or unspecified urgency (+0)")

    # 2. Budget score
    if budget_mentioned == "Yes":
        score += 30
        reasons.append("Budget mentioned (+30)")
    else:
        reasons.append("Budget not mentioned (+0)")

    # 3. Requirement completeness score
    if requirements_complete == "Yes":
        score += 30
        reasons.append("Requirements complete (+30)")
    else:
        reasons.append("Requirements incomplete (+0)")

    # 4. Priority classification
    if score >= 70:
        priority = "High"
    elif score >= 40:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "lead_score": score,
        "priority": priority,
        "reasons": reasons
    }


# Test the lead scoring system
if __name__ == "__main__":

    result = calculate_lead_score(
        urgency="High",
        budget_mentioned="Yes",
        requirements_complete="Yes"
    )

    print("Lead Score:", result["lead_score"])
    print("Priority:", result["priority"])

    print("\nScoring Explanation:")
    for reason in result["reasons"]:
        print("-", reason)

