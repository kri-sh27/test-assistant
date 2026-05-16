# AI-Powered Manual Testing Assistant Platform

Enterprise AI layer providing cognitive enablement to manual software verification cycles. Converts raw requirements into structured test plans and provides a specialized real-time QA copilot.

---

## 🚀 Quickstart Protocol

### 1. Project Directory Structure
Ensure your workspace is organized as follows:
```text
test-assistant/
├── .env
├── requirements.txt
├── backend/
│   └── main.py
└── frontend/
    └── app.py
```

### 2. Environment Setup & Dependency Installation
We use `uv` for lightning-fast environment and package management.

```bash
# Create a virtual environment using uv
uv venv

# Activate the virtual environment
# On macOS / Linux:
source .venv/bin/activate
# On Windows (PowerShell):
# .venv\Scripts\Activate.ps1
# On Windows (Command Prompt):
# .venv\Scripts\activate.bat

# Install modern compatible dependencies
uv pip install -r requirements.txt
```

### 3. Provision Credentials
Create a `.env` file in the root directory to store your OpenAI configuration securely:
```text
OPENAI_API_KEY=sk-proj-yourActualKeyHere...
```

### 4. Running the Local Infrastructure
Open two separate terminal windows with your virtual environment (`.venv`) activated in both:

*   **Terminal 1: Launch Backend API Gateway**
    ```bash
    python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
    ```

*   **Terminal 2: Launch Frontend Web UI Dashboard**
    ```bash
    streamlit run frontend/app.py --server.port 8501
    ```

---

## 📋 Interactive Playbook Examples

Navigate your browser to `http://localhost:8501` and run these validation scenarios inside the **Requirement Intelligence Engine** tab.

### Example 1: E-Commerce Payment Module (High Risk Testing)
*   **Requirement / User Story:**
    ```text
    As a premium customer, I want to apply a promo code "SUPER20" during checkout to receive a 20% discount on my cart total. The discount must only apply if the cart value is above ₹1,000. The maximum discount amount cannot exceed ₹500. The promo code cannot be combined with any other wallet balance or referral cashback points. It should expire precisely on midnight of the expiry date.
    ```
*   **Application Context:**
    ```text
    E-Commerce Mobile App & Checkout Gateway
    ```

### Example 2: File Upload & Registration Module (Boundary Value Testing)
*   **Requirement / User Story:**
    ```text
    As an applicant, I need to upload a profile photo and a PDF copy of my national ID card during registration. The profile photo must be in JPG or PNG format and must be between 100KB and 5MB in size. The ID document must be a flat PDF under 10MB. The system must scan files for malware before saving, and show an inline validation error immediately if any rule is broken.
    ```
*   **Application Context:**
    ```text
    B2B Enterprise Hiring Portal / Web App
    ```

---

## 💬 QA Copilot Realtime Assistant Guide

Click on the second tab labeled **"💬 QA Copilot Chat"** to engage the AI context layer. Use the bottom chat interface to submit specialized QA engineering requests:

### Scenario A: Automated Bug Report Drafting
Paste this string into the prompt interface to generate a production-ready bug report layout:
```text
I just found a bug where double-clicking the checkout button charges the customer's card twice instead of blocking the second request. Draft a professional, clear Jira bug report including clear Steps to Reproduce, Expected vs Actual results, and a Severity rating.
```

### Scenario B: Boundary Value Dataset Expansion
Force complex mathematical coverage boundaries by prompting:
```text
I am testing an age verification field that accepts ages from 18 to 65. Provide a complete list of boundary values, equivalent partitions, and specific negative test values I should pass.
```

### Scenario C: Core Infrastructure Log Decoding
Troubleshoot backend database errors during performance runs instantly:
```text
I am getting this database exception error in the application logs during stress testing: psycopg2.errors.OperationalError: FATAL: remaining connection slots are reserved for non-replication superuser connections. What does this mean from a testing perspective and how do I reproduce it?
```
