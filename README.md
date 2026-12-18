# 🔒 PrivacyLens — Data Privacy Scanner

**Paste any privacy policy. Know the truth in seconds.**

PrivacyLens is a lightweight Flask web application that scans privacy policies and terms of service for risky clauses such as data selling, third-party sharing, location tracking and indefinite data retention. It returns an easy-to-read **privacy risk score (0–100)**, a **Low / Medium / High** rating, and a list of findings with a plain-English explanation of why each one matters.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-backend-000000?logo=flask&logoColor=white)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JS-E34F26?logo=html5&logoColor=white)
![Type](https://img.shields.io/badge/analysis-rule--based-informational)

> ⚠️ **Disclaimer:** PrivacyLens is an awareness tool based on keyword matching. It is **not legal advice** and cannot replace a careful reading of a policy. Always review the original document for important decisions.

---

## 📑 Table of Contents

- [Why PrivacyLens?](#-why-privacylens)
- [Features](#-features)
- [Architecture](#-architecture)
- [Risk Categories](#-risk-categories)
- [How Scoring Works](#-how-scoring-works)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [API Reference](#-api-reference)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Limitations](#-limitations)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## 💡 Why PrivacyLens?

Most people accept privacy policies without reading them, because they are long, dense and written in legal language. PrivacyLens does the first pass for you: it highlights the clauses that deserve attention so you can quickly see what a service may do with your data.

---

## ✨ Features

- **One-click scanning** – paste a policy and get results instantly.
- **Risk score from 0 to 100** with a colour-coded Low / Medium / High rating.
- **10 risk categories** covering selling, sharing, tracking, retention, sensitive data and more.
- **Explainable findings** – each flag shows its severity, a plain-language explanation and the exact keywords that triggered it.
- **Summary statistics** – number of flags, words scanned and overall risk level.
- **Animated score ring** that changes colour with the result.
- **Built-in sample policy** – click *Load Sample* to try the app immediately.
- **Input validation** – rejects empty text or text shorter than 50 characters.
- **Live word counter** and loading indicator.
- **Responsive dark-themed interface**.
- **No database, no API keys, no external services** – your text is analysed by your own server.

---

## 🏗️ Architecture

![Architecture diagram]
<img width="467" height="754" alt="Screenshot 2026-12-18 185556" src="https://github.com/user-attachments/assets/11bd53d0-c016-4da6-9631-9906e0f61298" />


<details>
<summary>Text version of the architecture (Mermaid)</summary>

```mermaid
flowchart TD
    U((User)) -.->|submits text| EP

    subgraph WEB[Web Application]
        EP["Scan endpoint<br/><code>App.py</code>"]
        TPL["Home template<br/><code>index.html</code>"]
        EP -->|renders| TPL
    end

    subgraph POL[Policy Analysis]
        RS["Risk scanner<br/><code>Scanner.py</code>"]
        RA["Risk assessment<br/><code>Scanner.py</code>"]
        RS -->|returns| RA
    end

    EP -->|scans text| RS
```

</details>

| Component | File | Responsibility |
|-----------|------|----------------|
| Scan endpoint | `App.py` | Flask app; serves the home page and exposes the `POST /scan` endpoint with input validation |
| Home template | `templates/index.html` | User interface: text input, sample loader, score card, findings list |
| Risk scanner | `Scanner.py` | Matches the text against risk categories and keywords |
| Risk assessment | `Scanner.py` | Returns the score, risk level, colour, findings and statistics as JSON |
| Styling | `static/style.css` | Dark theme, score ring and responsive layout |

**Request flow**

1. The user pastes text and clicks **Scan for Risks**.
2. The browser sends the text as JSON to `POST /scan`.
3. `App.py` validates the input and calls `scan_text()` in `Scanner.py`.
4. The scanner returns a risk assessment, which Flask sends back as JSON.
5. The page renders the score, statistics and findings.

---

## 🎯 Risk Categories

Each category has a severity weight: 🔴 **3 = High**, 🟡 **2 = Medium**, 🟢 **1 = Low**.

| Category | Severity | What it means | Example keywords |
|----------|:--------:|---------------|------------------|
| Data Selling | 🔴 3 | Your personal data may be sold to others | `sell your data`, `monetize your data` |
| Sensitive Data Collection | 🔴 3 | Health, financial or biometric data may be collected | `health data`, `credit card`, `biometric`, `ssn` |
| Third-Party Sharing | 🟡 2 | Data may be shared with outside companies | `third-party`, `partners`, `affiliates` |
| Location Tracking | 🟡 2 | Your location may be tracked or stored | `location data`, `gps`, `precise location` |
| Behavioral Tracking | 🟡 2 | Your browsing habits may be monitored | `browsing history`, `cross-site`, `user behavior` |
| Data Retention Forever | 🟡 2 | Data may be kept for an unspecified period | `indefinitely`, `as long as necessary` |
| Policy Can Change Anytime | 🟡 2 | Terms may change without notifying you | `without prior notice`, `reserve the right to change` |
| Children's Data | 🟡 2 | The policy involves data related to children | `children`, `under 13`, `coppa` |
| Government/Legal Disclosure | 🟢 1 | Data may be shared with authorities | `law enforcement`, `court order` |
| Cookies & Trackers | 🟢 1 | Cookies or tracking technologies are used | `cookies`, `web beacons`, `fingerprinting` |

The full keyword lists live in `RISK_CATEGORIES` in `Scanner.py` and are easy to extend.

---

## 📊 How Scoring Works

1. The text is converted to lowercase and checked against every keyword in every category.
2. For each category with matches, the weight is multiplied by the number of **distinct keywords** found.
3. These values are added together, compared with the maximum possible total, and scaled to 0–100 (capped at 100).

```text
score = min( (total_weight / max_possible_weight) × 100 × 3 , 100 )
```

| Score | Rating | Colour |
|:-----:|:------:|:------:|
| 0 – 30 | **Low Risk** | 🟢 Green |
| 31 – 60 | **Medium Risk** | 🟡 Yellow |
| 61 – 100 | **High Risk** | 🔴 Red |

Findings are sorted by severity so the most serious issues appear first.

> The ×3 multiplier is a tuning factor, because real policies rarely contain every possible keyword. The score is a relative indicator of concern, **not** a precise measurement.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or later
- `pip`

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/venkatalakshmi21/data-privacy-scanner.git
cd data-privacy-scanner

# 2. (Optional) create a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the app

```bash
python App.py
```

Then open **http://127.0.0.1:5000** in your browser.

> The app runs Flask in debug mode (`app.run(debug=True)`). Turn debug mode off before deploying anywhere public.

---

## 🖥️ Usage

1. Open the app in your browser.
2. Paste a privacy policy or terms of service into the text box, or click **Load Sample**.
3. Click **Scan for Risks**.
4. Review the **risk score**, the **summary statistics** and the **What We Found** list.
5. Click **← Scan Another Policy** to start again.

### Example

Scanning the built-in sample policy (131 words) gives:

| Result | Value |
|--------|-------|
| Score | **100 / 100** |
| Rating | 🔴 **High Risk** |
| Risk flags | 10 |

Top findings: **Data Selling** (`sell your data`), **Sensitive Data Collection** (`health data`, `financial information`), **Third-Party Sharing** (`partners`, `affiliates`, `third-party`, `share your information`) and more.

---

## 🔌 API Reference

### `POST /scan`

Scans a block of text and returns a risk assessment.

**Request**

```json
{
  "text": "Your full privacy policy text (at least 50 characters)..."
}
```

**Successful response** — `200 OK`

```json
{
  "score": 100,
  "risk_level": "High Risk",
  "color": "red",
  "total_flags": 10,
  "word_count": 131,
  "findings": [
    {
      "category": "Data Selling",
      "explanation": "This policy may allow selling your personal data to others.",
      "keywords_found": ["sell your data"],
      "severity": 3
    }
  ]
}
```

**Error responses** — `400 Bad Request`

| Cause | Message |
|-------|---------|
| Empty text | `No text provided` |
| Fewer than 50 characters | `Text is too short. Please paste a full privacy policy or longer text.` |

**Try it with cURL**

```bash
curl -X POST http://127.0.0.1:5000/scan \
  -H "Content-Type: application/json" \
  -d '{"text": "We may sell your data to partners and keep your browsing history indefinitely without prior notice."}'
```

---

## 📁 Project Structure

```text
data-privacy-scanner/
├── App.py               # Flask app and /scan endpoint
├── Scanner.py           # Risk categories, keywords and scoring logic
├── templates/
│   └── index.html       # Home page (Flask renders from templates/)
├── static/
│   └── style.css        # Styling (served from /static/)
├── docs/
│   └── architecture.png # Architecture diagram
├── requirements.txt     # Python dependencies
└── README.md
```

> Flask looks for HTML files in `templates/` and CSS in `static/`, so keep this layout.

---

## 🧰 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| Analysis | Rule-based keyword matching |
| Frontend | HTML5, CSS3, vanilla JavaScript (Fetch API) |
| Fonts | Space Grotesk and Inter (Google Fonts) |

---

## ⚠️ Limitations

- **Keyword-based:** the scanner does not understand context or negation. A policy saying *"we do not sell your data"* can still match the Data Selling category.
- **Broad keywords:** words such as `children`, `partners` or `cookies` may appear in harmless contexts and raise the score.
- **English only.**
- **Not legal advice,** and it does not check compliance with laws such as GDPR, CCPA or COPPA.
- The score and thresholds are heuristic and have not been validated against real-world policies.

---

## 🗺️ Roadmap

- [ ] Detect negations (e.g. "we do not sell your data")
- [ ] Add phrase and context-aware matching, or an NLP / LLM-based analysis mode
- [ ] Scan policies directly from a URL
- [ ] Upload PDF and TXT files
- [ ] Export results as PDF or JSON
- [ ] Highlight matched keywords inside the original text
- [ ] Add GDPR / CCPA-specific checks
- [ ] Unit tests for the scoring logic
- [ ] Deployment guide (Render, Railway or Docker)

---

## 👤 Author

**Venkata Lakshmi** – [@venkatalakshmi21](https://github.com/venkatalakshmi21)

If you found this project useful, consider giving it a ⭐ on GitHub!
