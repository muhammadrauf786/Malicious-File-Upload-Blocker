# Smart File Upload Securer

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Malicious File Upload Blocker is an educational tool that inspects simulated file upload metadata (filename, extension, and MIME type/magic bytes). It identifies dangerous file types (like PHP scripts or executables) or obfuscated files (e.g., an executable masquerading as a `.png`). It uses OpenAI to generate secure Python code snippets for safely handling file uploads in web applications.

## Features
- **File Introspection:** Analyzes file metadata to spot mismatches between extensions and MIME types.
- **Vulnerability Triage:** Flags files that can lead to Remote Code Execution (RCE) if uploaded to a web root.
- **AI Remediation:** Provides a secure implementation snippet demonstrating how to validate and store uploads safely.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the script against a mock JSON file representing uploaded files:
```bash
python src/upload_blocker.py --files mock_uploads.json
```
