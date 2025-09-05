# Product Requirements Document (PRD)

**Project Title:** Smart File Upload Securer (Malicious File Upload Blocker)
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Web Developers, Security Testers.

## 1. Executive Summary & Objective
The Malicious File Upload Blocker examines a simulated incoming file (checking its filename, extension, and mock magic bytes) to determine if it is a safe upload (e.g., an image) or a dangerous executable/script (e.g., `.php`, `.exe`, `.sh`). It uses an LLM to explain the potential impact of allowing the specific dangerous file type and generates a secure Python code snippet demonstrating how to properly validate uploads (e.g., checking MIME types and using secure filenames).

## 2. Core Features & Capabilities
- **File Introspection:** Parses metadata of an incoming file (name, extension, mock magic bytes/MIME type).
- **Rule Engine:** Detects dangerous extensions (like `.php`, `.jsp`, `.exe`, `.sh`, `.py`) and mismatches between extension and magic bytes (e.g., `image.png` but magic bytes say it's a PHP script).
- **AI Remediation:** Queries OpenAI to explain the risk (e.g., Remote Code Execution) and provide a secure Flask/Django upload handling snippet.
- **Reporting:** Structured JSON output.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Malicious_File_Upload_Blocker/
├── Malicious_File_Upload_Blocker_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── upload_blocker.py
└── tests/
    └── test_upload_blocker.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Secure Coding Practices.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for malicious file upload blocker`.
  - **Commit 2:** Message: `Add extension and magic bytes mismatch checks`.
  - **Commit 3:** Message: `Integrate LLM to generate secure file upload remediation code`.

## 5. Security & Edge Cases
- **Defense in Depth:** The AI should emphasize that extension checking alone is insufficient, and magic byte validation + storing uploads outside the web root is required.
