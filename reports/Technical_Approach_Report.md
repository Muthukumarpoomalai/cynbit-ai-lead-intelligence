# Technical Approach Report
## Cynbit Technologies

**Assessment:** AI/ML Engineer Intern  
**Project:** AI-Powered Lead Intelligence and Response Quality Assurance System  
**Prepared by:** Muthukumar P  
**Date:** December 2, 2026

---

## 1. Project Overview

The AI-Powered Lead Intelligence and Response Quality Assurance System is a prototype designed to analyze customer enquiries, identify service requirements, prioritize potential leads, and evaluate proposed customer responses.

The system combines Natural Language Processing, Machine Learning, rule-based extraction, information retrieval, and a Streamlit dashboard.

## 2. System Architecture

The application follows this processing pipeline:

1. Customer submits an enquiry and proposed response.
2. Text is converted into TF-IDF features.
3. A Logistic Regression model predicts the service category.
4. A confidence threshold identifies uncertain classifications.
5. Rule-based extraction identifies customer requirements.
6. A scoring mechanism calculates lead priority.
7. Cosine similarity retrieves relevant service information.
8. Response evaluation checks wording similarity against retrieved information.
9. The dashboard displays results and human review recommendations.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Text Vectorization | TF-IDF |
| Classification | Logistic Regression |
| Machine Learning | Scikit-learn |
| Similarity Measurement | Cosine Similarity |
| Model Persistence | Joblib |
| User Interface | Streamlit |
| Data Storage | CSV, JSON |
| Version Control | Git, GitHub |

## 4. Machine Learning Approach

### 4.1 Service Classification

A supervised classification model is implemented using TF-IDF vectorization and Logistic Regression.

The model categorizes enquiries into:

- AI Automation
- Software Development
- Cloud Infrastructure
- Digital Marketing
- Other

The dataset contains 50 synthetic customer enquiries, with 10 examples per category.

The data is divided into training and testing sets using an 80:20 stratified split.

TF-IDF converts enquiry text into numerical features. Logistic Regression learns patterns associated with each service category.

The trained model and vectorizer are saved using Joblib.

### 4.2 Classification Confidence

The application uses the model's maximum predicted class probability as a confidence indicator.

A provisional threshold of 40% is configured.

If the maximum score falls