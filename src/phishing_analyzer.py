import argparse
import re
import urllib.parse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def extract_urls(text: str) -> list:
    pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
    return re.findall(pattern, text)

def check_typosquatting(url: str) -> bool:
    """Basic heuristic checking for common typo-squatting domains."""
    parsed = urllib.parse.urlparse(url)
    domain = parsed.netloc.lower()
    
    suspicious_keywords = ['update', 'security', 'login', 'verify', 'account']
    popular_brands = ['paypal', 'apple', 'microsoft', 'google', 'amazon']
    
    if any(keyword in domain for keyword in suspicious_keywords) and any(brand in domain for brand in popular_brands):
        return True
    return False

def analyze_urgency(text: str) -> dict:
    if not openai:
        return {"urgency_score": 0, "analysis": "OpenAI not installed."}
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"urgency_score": 0, "analysis": "OPENAI_API_KEY not set."}

    openai.api_key = api_key
    prompt = f"Analyze the following email text for social engineering tactics (urgency, threats, authority impersonation). Provide a score from 1 to 10 where 10 is highly urgent/threatening. Return a JSON object with 'urgency_score' and 'analysis'.\n\nText: {text}"
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a cybersecurity expert analyzing emails. Output valid JSON only."},
                {"role": "user", "content": prompt}
            ],
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"urgency_score": 0, "analysis": f"Error: {str(e)}"}

def main():
    parser = argparse.ArgumentParser(description="AI Phishing Email Audit")
    parser.add_argument("--text", type=str, required=True, help="Email body text to analyze")
    args = parser.parse_args()

    print("Analyzing email...\n")
    
    urls = extract_urls(args.text)
    typosquatting_found = False
    suspicious_urls = []
    
    for url in urls:
        if check_typosquatting(url):
            typosquatting_found = True
            suspicious_urls.append(url)
            
    ai_analysis = analyze_urgency(args.text)
    
    base_risk = ai_analysis.get('urgency_score', 0)
    if typosquatting_found:
        base_risk = min(10, base_risk + 4)
        
    report = {
        "overall_risk_score": base_risk,
        "urls_extracted": urls,
        "suspicious_urls": suspicious_urls,
        "ai_analysis": ai_analysis
    }
    
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
