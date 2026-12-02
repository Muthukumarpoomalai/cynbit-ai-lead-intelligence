# AI-Powered Lead Intelligence & Response Quality Assurance System

A lightweight AI/ML prototype that analyzes customer enquiries, classifies service requirements, prioritizes potential leads, retrieves relevant service information, and evaluates proposed customer responses.

## Project Overview

This project demonstrates how Machine Learning and Natural Language Processing can support customer enquiry management.

The application provides:
- Automatic service category classification.
- Customer requirement extraction.
- Explainable lead scoring.
- Service information retrieval.
- Proposed response relevance evaluation.
- Human review recommendations.
- Interactive Streamlit dashboard.

## System Workflow

Customer Enquiry  
↓  
TF-IDF Text Vectorization  
↓  
Logistic Regression Classification  
↓  
Requirement Extraction  
↓  
Explainable Lead Scoring  
↓  
Service Information Retrieval  
↓  
Response Quality Evaluation  
↓  
Streamlit Dashboard

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Cosine Similarity
- Streamlit
- Joblib
- CSV and JSON
- Git and GitHub

## Service Categories

1. AI Automation
2. Software Development
3. Cloud Infrastructure
4. Digital Marketing
5. Other / Unclassified

## Machine Learning Model

The classification model uses TF-IDF vectorization and Logistic Regression.

- Dataset: 250 synthetic customer enquiries.
- Categories: 5, with 50 records per category.
- Training/testing split: 80:20 stratified split.
- Test accuracy: 90% (50 held-out test records).
- Model persistence: Joblib.

**Note:** The dataset is synthetic. The reported accuracy represents prototype evaluation and does not establish real-world performance.

## Live Demo

[Open AI-Powered Lead Intelligence Application](https://cynbit-ai-lead-intelligence-4l3b3lxgji2sttsptebz2d.streamlit.app/)

**GitHub Repository:** https://github.com/Muthukumarpoomalai/cynbit-ai-lead-intelligence

## Lead Scoring

The prototype uses a rule-based scoring system:

| Factor | Score |
|---|---:|
| High urgency | 40 |
| Medium urgency | 25 |
| Budget mentioned | 30 |
| Requirements complete | 30 |

Priority levels:
- High: 70+
- Medium: 40–69
- Low: Below 40

## Project Structure

```text
cynbit-ai-lead-intelligence/
│
├── data/
│   ├── customer_enquiries.csv
│   └── service_knowledge_base.json
│
├── models/
│   └── service_classifier.pkl
│
├── src/
│   ├── classification.py
│   ├── extraction.py
│   ├── lead_scoring.py
│   ├── retrieval.py
│   └── response_generator.py
│
├── reports/
│   ├── AI_Opportunity_Report.md
│   └── Technical_Approach_Report.md
│
├── screenshots/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Muthukumarpoomalai/cynbit-ai-lead-intelligence.git
cd cynbit-ai-lead-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing

The prototype was tested with sample enquiries covering AI Automation, Software Development, Cloud Infrastructure, Digital Marketing, and unrelated requests.

It also checks empty or unrelated proposed responses and recommends human review when appropriate.

## Limitations

- Uses a synthetic dataset of 250 records and requires validation with real-world       enquiries.
- Classification performance requires further validation.
- Requirement extraction uses keyword-based rules.
- Lead scoring is rule-based, not a trained conversion model.
- Response similarity does not prove factual correctness.
- Human review is required before sending customer responses.

## Future Enhancements

- Larger and more diverse training datasets.
- Improved NLP-based requirement extraction.
- Better semantic information retrieval.
- Evidence-based response verification.
- CRM integration.
- Human review and feedback workflows.
- Production deployment and monitoring.

## Assessment Context

**Organization:** Cynbit Technologies  
**Assessment:** AI/ML Engineer Intern  
**Project:** AI-Powered Lead Intelligence & Response Quality Assurance System  
**Author:** Muthukumar P

This project is an assessment-level proof of concept developed using synthetic data. It does not use private Cynbit customer data or claim integration with existing company systems.

## 📸 Project Screenshots

### 1. Customer Enquiry
![Customer Enquiry](screenshots/1_customer_enquiry.png)

### 2. Analysis Results
![Analysis Results](screenshots/2_analysis_results.png)

### 3. Lead Scoring
![Lead Scoring](screenshots/3_lead_scoring.png)

### 4. Response Quality Assurance
![Response Quality](screenshots/4_response_quality.png)