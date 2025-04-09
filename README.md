# AI Phishing Email Audit

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## White-Hat Educational Disclaimer
**WARNING:** This tool is purely for educational purposes and white-hat security auditing. Do not rely on this exclusively for enterprise email filtering.

## Description
The AI Phishing Email Audit tool parses raw email content to detect phishing indicators. It extracts URLs to check for typo-squatting heuristics and uses OpenAI to analyze the linguistic urgency/threats common in social engineering.

## Features
- URL Extraction and Typo-squatting detection.
- Linguistic urgency analysis using AI.
- Outputs a comprehensive JSON risk score.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run a text analysis:
```bash
python src/phishing_analyzer.py --text "Urgent! Click here to verify your account: http://paypal-security-update.com"
```
