
from retrieval import retrieve_service_information

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Minimum text similarity for a potentially relevant response
RESPONSE_SIMILARITY_THRESHOLD = 0.15


def evaluate_response(customer_enquiry, proposed_response):

    # Handle empty inputs
    if not customer_enquiry or not customer_enquiry.strip():
        return {
            "service": "Other / Unclassified",
            "similarity_score": 0.0,
            "evaluation": "Needs Human Review - Customer enquiry is empty"
        }

    if not proposed_response or not proposed_response.strip():
        return {
            "service": "Other / Unclassified",
            "similarity_score": 0.0,
            "evaluation": "Needs Human Review - Proposed response is empty"
        }

    # Retrieve relevant service information
    retrieved = retrieve_service_information(customer_enquiry)

    # Stop evaluation if no relevant service was found
    if retrieved["service"] == "Other / Unclassified":
        return {
            "service": retrieved["service"],
            "similarity_score": 0.0,
            "evaluation": (
                "Needs Human Review - No relevant service information found"
            )
        }

    service_description = retrieved["description"]

    # Compare response wording with retrieved service information
    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        vectors = vectorizer.fit_transform([
            service_description,
            proposed_response
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

    except ValueError:
        similarity = 0.0

    similarity = float(similarity)

    # Evaluate response relevance
    if similarity >= RESPONSE_SIMILARITY_THRESHOLD:
        status = (
            "Potentially relevant wording - Human Review Required "
            "for factual verification"
        )
    else:
        status = (
            "Needs Human Review - Low information overlap"
        )

    return {
        "service": retrieved["service"],
        "similarity_score": round(similarity, 3),
        "evaluation": status
    }


# Test response evaluation
if __name__ == "__main__":

    test_cases = [
        {
            "enquiry": "We need an AI chatbot for customer support",
            "response": "We provide AI chatbot and workflow automation solutions."
        },
        {
            "enquiry": "We need an AI chatbot for customer support",
            "response": "We provide wedding photography and catering services."
        },
        {
            "enquiry": "I am looking for wedding photography and catering services.",
            "response": "We provide professional photography and catering."
        }
    ]

    for test in test_cases:

        result = evaluate_response(
            test["enquiry"],
            test["response"]
        )

        print("\nCustomer Enquiry:", test["enquiry"])
        print("Proposed Response:", test["response"])
        print("Retrieved Service:", result["service"])
        print("Response Similarity:", result["similarity_score"])
        print("Evaluation:", result["evaluation"])
        print("-" * 60)
