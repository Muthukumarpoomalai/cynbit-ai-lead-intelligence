
import re


def extract_requirements(enquiry):

    text = enquiry.lower()

    # 1. Industry extraction
    industries = [
        "healthcare",
        "retail",
        "finance",
        "education",
        "technology",
        "manufacturing",
        "ecommerce",
        "real estate",
        "hospitality"
    ]

    industry = "Not specified"

    for item in industries:
        if item in text:
            industry = item.title()
            break

    # 2. Urgency extraction
    high_keywords = ["urgent", "urgently", "immediately", "asap"]
    medium_keywords = ["soon", "within a month", "this month"]

    if any(word in text for word in high_keywords):
        urgency = "High"
    elif any(word in text for word in medium_keywords):
        urgency = "Medium"
    else:
        urgency = "Not specified"

    
    # 3. Budget detection
    budget_pattern = r"(₹|rs\.?|inr|\$|budget of)\s?\d+"

    budget_confirmation_keywords = [
        "budget approved",
        "budget is approved",
        "budget confirmed",
        "budget is confirmed",
        "budget available",
        "budget is available",
        "budget allocated",
        "funding approved"
    ]

    budget_mentioned = (
        bool(re.search(budget_pattern, text))
        or any(
            phrase in text
            for phrase in budget_confirmation_keywords
        )
    )


    # 4. Requirement completeness
    requirement_keywords = [
        "need",
        "want",
        "looking for",
        "require",
        "build",
        "develop"
    ]

    requirements_complete = any(
        word in text for word in requirement_keywords
    ) and industry != "Not specified"

    return {
        "industry": industry,
        "urgency": urgency,
        "budget_mentioned": (
            "Yes" if budget_mentioned else "No"
        ),
        "requirements_complete": (
            "Yes" if requirements_complete else "No"
        )
    }


# Test the extraction system
if __name__ == "__main__":

    enquiry = (
        "We are a healthcare company. "
        "We urgently need an AI chatbot for customer support "
        "with a budget of ₹2 lakhs."
    )

    result = extract_requirements(enquiry)

    print("Customer Enquiry:", enquiry)
    print("\nExtracted Requirements:")

    for key, value in result.items():
        print(f"{key}: {value}")
