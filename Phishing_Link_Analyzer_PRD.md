# Product Requirements Document (PRD)

**Project Title:** AI Phishing Email Audit
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Security Awareness Teams, Employees.

## 1. Executive Summary & Objective
The AI Phishing Email Audit tool (Phishing Link Analyzer) parses raw email content (or given URLs) to detect phishing indicators. It analyzes the linguistic urgency of the email body via LLM and cross-references extracted URLs against known suspicious patterns.

## 2. Core Features & Capabilities
- **URL Extraction:** Uses Python regex to parse URLs from plain text.
- **Urgency Analysis:** OpenAI assesses the email body text for social engineering tactics (urgency, threats, authority impersonation).
- **Domain Typo-Squatting Check:** Basic heuristic checking for common typo-squatting domains (e.g., `paypal-security.com` vs `paypal.com`).
- **Risk Score Output:** Returns a JSON object with a risk score from 1-10.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `urllib`, `re`, `json`

### 3.1 Required Directory Structure
```text
Phishing_Link_Analyzer/
├── Phishing_Link_Analyzer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── phishing_analyzer.py
└── tests/
    └── test_phishing_analyzer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Concise and focused on educational email hygiene.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup of AI Phishing Link Analyzer`.
  - **Commit 2:** Message: `Add URL extraction and heuristic domain checking`.
  - **Commit 3:** Message: `Integrate LLM social engineering urgency analysis`.

## 5. Security & Edge Cases
- **Safety Guidelines:** Do not fetch or download contents from suspicious URLs; purely analyze the text and domain name strings.
- **Disclaimer:** Educational tool. Do not rely exclusively on this for enterprise email filtering.
