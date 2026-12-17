import re
 
# Risk categories with keywords and their risk weight (1-3)
RISK_CATEGORIES = {
    "Data Selling": {
        "keywords": ["sell your data", "sell your information", "sell personal data", "monetize your data"],
        "weight": 3,
        "explanation": "This policy may allow selling your personal data to others."
    },
    "Third-Party Sharing": {
        "keywords": ["third party", "third-party", "partners", "affiliates", "share your data", "share your information", "share with"],
        "weight": 2,
        "explanation": "Your data may be shared with outside companies or partners."
    },
    "Location Tracking": {
        "keywords": ["location data", "gps", "geolocation", "track your location", "precise location"],
        "weight": 2,
        "explanation": "Your location may be tracked or stored."
    },
    "Behavioral Tracking": {
        "keywords": ["track your activity", "browsing history", "behavioral data", "user behavior", "track across", "cross-site"],
        "weight": 2,
        "explanation": "Your online behavior and browsing habits may be monitored."
    },
    "Data Retention Forever": {
        "keywords": ["indefinitely", "as long as necessary", "retain your data", "we keep your data", "we store your data"],
        "weight": 2,
        "explanation": "Your data may be stored for an unspecified or very long period."
    },
    "Policy Can Change Anytime": {
        "keywords": ["reserve the right to change", "may update this policy", "modify at any time", "change without notice", "without prior notice"],
        "weight": 2,
        "explanation": "They can change privacy terms without notifying you."
    },
    "Government/Legal Disclosure": {
        "keywords": ["law enforcement", "government request", "legal obligation", "court order", "comply with law"],
        "weight": 1,
        "explanation": "Your data may be shared with government or legal authorities."
    },
    "Cookies & Trackers": {
        "keywords": ["cookies", "web beacons", "pixel tags", "tracking pixel", "fingerprinting"],
        "weight": 1,
        "explanation": "Cookies or tracking technologies are used to monitor you."
    },
    "Children's Data": {
        "keywords": ["children", "child", "under 13", "coppa", "minor"],
        "weight": 2,
        "explanation": "This policy involves data collection related to children."
    },
    "Sensitive Data Collection": {
        "keywords": ["health data", "medical", "financial information", "credit card", "biometric", "face recognition", "ssn", "social security"],
        "weight": 3,
        "explanation": "Sensitive personal data like health or financial info may be collected."
    },
}
 
def scan_text(text):
    text_lower = text.lower()
    findings = []
    total_weight = 0
 
    for category, info in RISK_CATEGORIES.items():
        matched_keywords = []
        for keyword in info["keywords"]:
            if keyword in text_lower:
                matched_keywords.append(keyword)
 
        if matched_keywords:
            findings.append({
                "category": category,
                "explanation": info["explanation"],
                "keywords_found": list(set(matched_keywords)),
                "severity": info["weight"]  # 1=low, 2=medium, 3=high
            })
            total_weight += info["weight"] * len(set(matched_keywords))
 
    # Calculate score out of 100
    max_possible = sum(v["weight"] * len(v["keywords"]) for v in RISK_CATEGORIES.values())
    score = min(int((total_weight / max_possible) * 100 * 3), 100)
 
    if score <= 30:
        risk_level = "Low Risk"
        color = "green"
    elif score <= 60:
        risk_level = "Medium Risk"
        color = "yellow"
    else:
        risk_level = "High Risk"
        color = "red"
 
    # Sort findings by severity descending
    findings.sort(key=lambda x: x["severity"], reverse=True)
 
    return {
        "score": score,
        "risk_level": risk_level,
        "color": color,
        "findings": findings,
        "total_flags": len(findings),
        "word_count": len(text.split())
    }
 