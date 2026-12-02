
import streamlit as st
import sys

sys.path.append("src")

from classification import vectorizer, model
from extraction import extract_requirements
from lead_scoring import calculate_lead_score
from retrieval import retrieve_service_information
from response_generator import evaluate_response


# Page configuration
st.set_page_config(
    page_title="Cynbit AI Lead Intelligence",
    page_icon="🤖",
    layout="wide"
)

# Application heading
st.title("🤖 AI-Powered Lead Intelligence")
st.caption("Lead Analysis & Response Quality Assurance System")

st.divider()

# Customer inputs
st.subheader("Customer Enquiry")

enquiry = st.text_area(
    "Enter customer enquiry",
    placeholder="Example: We are a healthcare company. We urgently need an AI chatbot for customer support with a budget of ₹2 lakhs."
)

proposed_response = st.text_area(
    "Proposed customer response",
    placeholder="Enter the response you want to evaluate."
)


# Analyze button
if st.button("Analyze Enquiry", type="primary"):

    if not enquiry.strip():
        st.warning("Please enter a customer enquiry.")

    else:

        # 1. Service Classification with Confidence Threshold
        enquiry_vector = vectorizer.transform([enquiry])

        probabilities = model.predict_proba(enquiry_vector)[0]

        confidence = float(max(probabilities))

        predicted_service = model.classes_[probabilities.argmax()]

        CONFIDENCE_THRESHOLD = 0.40

        if confidence < CONFIDENCE_THRESHOLD:
            predicted_service = "Other / Unclassified"

        # 2. Requirement Extraction
        requirements = extract_requirements(enquiry)

        # 3. Lead Scoring
        lead = calculate_lead_score(
            requirements["urgency"],
            requirements["budget_mentioned"],
            requirements["requirements_complete"]
        )

        # 4. Service Retrieval
        retrieved = retrieve_service_information(enquiry)

        # 5. Analysis Results
        st.subheader("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Predicted Service",
            predicted_service
        )

        col2.metric(
            "Lead Score",
            lead["lead_score"]
        )

        col3.metric(
            "Priority",
            lead["priority"]
        )

        st.divider()

        # Classification Confidence
        st.subheader("Classification Confidence")

        st.metric(
            "Model Confidence",
            f"{confidence:.1%}"
        )

        st.caption(
            f"Confidence threshold: {CONFIDENCE_THRESHOLD:.0%}"
        )

        if confidence < CONFIDENCE_THRESHOLD:
            st.warning(
                "Low classification confidence. "
                "Manual review is recommended."
            )
        else:
            st.success(
                "Classification passed the configured confidence threshold."
            )

        st.divider()

        # Customer Requirements
        st.subheader("Customer Requirements")

        st.json(requirements)

        # Lead Scoring Explanation
        st.subheader("Lead Scoring Explanation")

        for reason in lead["reasons"]:
            st.write("•", reason)

        st.divider()

        # Retrieved Service Information
        st.subheader("Retrieved Service Information")

        st.write("Service:", retrieved["service"])

        st.write("Description:", retrieved["description"])

        st.write(
            "Similarity:",
            retrieved["similarity_score"]
        )

        st.divider()

        # Response Quality Assurance
        st.subheader("Response Quality Assurance")

        if proposed_response.strip():

            evaluation = evaluate_response(
                enquiry,
                proposed_response
            )

            st.write(
                "Response Similarity:",
                evaluation["similarity_score"]
            )

            if (
                "Human Review Required" in evaluation["evaluation"]
                or "Needs Human Review" in evaluation["evaluation"]
            ):
                st.warning(evaluation["evaluation"])
            else:
                st.info(evaluation["evaluation"])

        else:
            st.warning(
                "Enter a proposed customer response to evaluate it."
            )
