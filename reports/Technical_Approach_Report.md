# Technical Approach Report
## Cynbit Technologies

**Assessment:** AI/ML Engineer Intern  
**Project:** AI-Powered Lead Intelligence and Response Quality Assurance System  
**Prepared by:** Muthukumar P  
**Date:** December 2, 2026

---

## 1. Project Overview

The AI-Powered Lead Intelligence and Response Quality Assurance System is a prototype designed to analyze customer enquiries, identify service requirements, prioritize potential leads, and evaluate proposed customer responses.

The system combines Natural Language Processing (NLP), Machine Learning, rule-based extraction, information retrieval, and a Streamlit dashboard.

The primary objective is to demonstrate how AI-assisted lead analysis and response quality checks can support customer enquiry management.

## 2. System Architecture

The application follows this processing pipeline:

1. Customer submits an enquiry and proposed response.
2. Enquiry text is converted into TF-IDF features.
3. A Logistic Regression model predicts the service category.
4. A confidence threshold identifies uncertain classifications.
5. Rule-based extraction identifies customer requirements.
6. A scoring mechanism calculates lead priority.
7. TF-IDF and cosine similarity retrieve relevant service information.
8. Response evaluation checks wording similarity against retrieved information.
9. The dashboard displays analysis results and human review recommendations.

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

The model categorizes enquiries into five service categories:

- AI Automation
- Software Development
- Cloud Infrastructure
- Digital Marketing
- Other

The dataset contains 250 synthetic customer enquiries, with 50 examples per category. An 80:20 stratified train-test split is used, resulting in 200 training records and 50 testing records.

The model achieved 90% accuracy on the 50-record test set. Since the dataset is synthetic, this result should be treated as a prototype evaluation rather than a measure of real-world performance.

TF-IDF converts enquiry text into numerical features. Logistic Regression learns patterns associated with each service category.

The trained model and vectorizer are saved using Joblib.

### 4.2 Classification Confidence

The application uses the model's maximum predicted class probability as a confidence indicator.

A provisional threshold of 40% is configured.

If the maximum predicted probability meets or exceeds the threshold, the classification passes the configured confidence check. Otherwise, the result can be flagged for further review.

This confidence value is a model probability, not a guarantee that the prediction is correct.

## 5. Requirement Extraction

A rule-based extraction module identifies important information from customer enquiries.

The module uses keyword matching and regular expressions to extract:

- **Industry:** Identifies industries such as Healthcare, Retail, Finance, Education, Technology, Manufacturing, E-commerce, Real Estate, and Hospitality.
- **Urgency:** Identifies urgency using keywords such as urgent, immediately, and ASAP.
- **Budget:** Detects numerical budget mentions and phrases such as budget approved, budget confirmed, and funding approved.
- **Requirement Completeness:** Checks for service requirement keywords and an identified industry.

The extraction process is lightweight and does not require an external LLM API.

The extracted information is displayed in the dashboard to support lead analysis.

## 6. Lead Scoring Mechanism

A rule-based scoring mechanism prioritizes potential leads based on three factors.

| Factor | Condition | Score |
|---|---|---:|
| Urgency | High | +40 |
| Urgency | Medium | +25 |
| Budget | Mentioned or confirmed | +30 |
| Requirements | Complete | +30 |

The maximum possible score is 100.

### Priority Classification

| Score | Priority |
|---|---|
| 70–100 | High |
| 40–69 | Medium |
| Below 40 | Low |

The scoring system is designed to be explainable. Each lead score is accompanied by the factors contributing to the final result.

## 7. Information Retrieval

The system uses TF-IDF vectorization and cosine similarity to identify service information relevant to a customer enquiry.

A structured JSON knowledge base contains descriptions of the five service categories.

The retrieval module:

1. Loads service descriptions from the knowledge base.
2. Converts the enquiry and service descriptions into TF-IDF vectors.
3. Calculates cosine similarity.
4. Identifies the most relevant service description.
5. Uses a configured similarity threshold to determine whether the retrieved information is sufficiently relevant for the prototype.

A provisional retrieval threshold of 0.20 is used. Low-similarity results can be flagged for manual review.

The knowledge base contains prototype service descriptions and is not based on confidential internal Cynbit data.

## 8. Response Quality Assurance

The response quality assurance module evaluates a proposed customer response against the retrieved service information.

It calculates cosine similarity using TF-IDF representations.

A provisional similarity threshold of 0.15 is configured.

The system uses the similarity result to identify potential wording overlap and flag responses for human review when necessary.

**Important limitation:** Text similarity measures wording overlap, not factual correctness, completeness, or whether a service commitment is actually supported. Therefore, the system does not automatically certify responses as factually accurate.

Human verification is required before a response is approved or sent to a customer.

## 9. User Interface and Deployment

The application is developed using Streamlit.

The dashboard allows users to:

- Enter customer enquiries.
- Provide proposed customer responses.
- View predicted service categories.
- Review classification confidence.
- Inspect extracted customer requirements.
- View lead scores and priority levels.
- Examine retrieved service information.
- Review response quality indicators.

The application is deployed using Streamlit Community Cloud.

**Live Application:**  
https://cynbit-ai-lead-intelligence-4l3b3lxgji2sttsptebz2d.streamlit.app/

**GitHub Repository:**  
https://github.com/Muthukumarpoomalai/cynbit-ai-lead-intelligence

## 10. Execution Instructions

### Prerequisites

- Python 3.10 or compatible version
- pip
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/Muthukumarpoomalai/cynbit-ai-lead-intelligence.git
cd cynbit-ai-lead-intelligence
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

The application will open in the browser.

## 11. Limitations and Future Improvements

### Current Limitations

- The model is trained on a synthetic dataset and requires validation using real-world enquiries.
- Keyword-based requirement extraction may miss information expressed in unfamiliar wording.
- Classification confidence does not guarantee prediction correctness.
- TF-IDF similarity does not understand the complete meaning or factual accuracy of a response.
- The prototype does not use an external LLM or implement LLM-based prompt engineering.
- The application requires human review for uncertain classifications and response verification.

### Future Improvements

- Evaluate the classifier using larger and more diverse real-world datasets.
- Improve requirement extraction using Named Entity Recognition (NER).
- Explore semantic embeddings for better information retrieval.
- Integrate an LLM with carefully designed prompts and factual grounding.
- Add CRM integration and lead management capabilities.
- Introduce user authentication, monitoring, and production-level testing.

## 12. Conclusion

The AI-Powered Lead Intelligence and Response Quality Assurance System demonstrates a lightweight approach to customer enquiry classification, requirement extraction, lead prioritization, service information retrieval, and response similarity evaluation.

By combining machine learning with explainable rule-based logic and human review, the prototype provides a foundation for exploring AI-assisted customer enquiry management.

The implementation is intended as a proof of concept and would require further testing, validation, and integration before production deployment.