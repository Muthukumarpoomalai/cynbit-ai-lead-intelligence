
import json

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load knowledge base
with open("data/service_knowledge_base.json", "r", encoding="utf-8") as file:
    knowledge_base = json.load(file)


# Extract service descriptions
documents = [
    item["description"] for item in knowledge_base
]


# Create TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words="english")

document_vectors = vectorizer.fit_transform(documents)


# Minimum similarity required to accept a service match
SIMILARITY_THRESHOLD = 0.20


def retrieve_service_information(query):

    # Handle empty input
    if not query or not query.strip():
        return {
            "service": "Other / Unclassified",
            "description": "No valid enquiry provided.",
            "similarity_score": 0.0
        }

    # Convert enquiry into TF-IDF vector
    query_vector = vectorizer.transform([query])

    # Calculate cosine similarity
    similarities = cosine_similarity(
        query_vector,
        document_vectors
    )[0]

    # Find the highest similarity
    best_index = similarities.argmax()
    best_score = float(similarities[best_index])

    # Apply threshold
    if best_score < SIMILARITY_THRESHOLD:
        return {
            "service": "Other / Unclassified",
            "description": "No sufficiently relevant service information found. Manual review is recommended.",
            "similarity_score": round(best_score, 3)
        }

    return {
        "service": knowledge_base[best_index]["service"],
        "description": knowledge_base[best_index]["description"],
        "similarity_score": round(best_score, 3)
    }


# Test retrieval
if __name__ == "__main__":

    test_queries = [
        "We need an AI chatbot for customer support",
        "I am looking for wedding photography and catering services."
    ]

    for query in test_queries:

        result = retrieve_service_information(query)

        print("\nCustomer Query:", query)
        print("Retrieved Service:", result["service"])
        print("Description:", result["description"])
        print("Similarity Score:", result["similarity_score"])
