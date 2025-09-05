import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

DANGEROUS_EXTENSIONS = ['.php', '.php5', '.phtml', '.sh', '.bash', '.exe', '.bat', '.cmd', '.jsp', '.py']

# Mapping extensions to their expected simple mime types for mock validation
EXPECTED_MIME = {
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.gif': 'image/gif',
    '.txt': 'text/plain',
    '.pdf': 'application/pdf'
}

def load_uploads(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading uploads mock file: {e}")
        sys.exit(1)

def scan_file(file_info: dict) -> list:
    findings = []
    filename = file_info.get("filename", "").lower()
    reported_mime = file_info.get("reported_mime", "").lower()
    magic_mime = file_info.get("magic_mime", "").lower()
    
    ext = os.path.splitext(filename)[1]
    
    if ext in DANGEROUS_EXTENSIONS:
        findings.append(f"Dangerous extension '{ext}' detected. Potential RCE risk.")
        
    if reported_mime != magic_mime:
        findings.append(f"MIME type spoofing detected. Reported: {reported_mime}, Actual (Magic): {magic_mime}")
        
    expected = EXPECTED_MIME.get(ext)
    if expected and magic_mime != expected:
        findings.append(f"Extension/Content mismatch. Extension '{ext}' does not match actual content '{magic_mime}'.")
        
    return findings

def ai_secure_upload_snippet(findings: list) -> str:
    if not openai:
        return "OpenAI not installed. Snippet skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Snippet skipped."

    openai.api_key = api_key
    
    prompt = f"""You are a Web Application Security Engineer.
I am testing a file upload function and found the following vulnerabilities in an uploaded file:
{', '.join(findings)}

Please provide a secure Python (Flask/Werkzeug) code snippet that safely validates file uploads (checking both extensions and magic bytes using something like `python-magic`) and uses `secure_filename`. Keep it concise.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a secure coding assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Smart File Upload Securer")
    parser.add_argument("--files", type=str, required=True, help="Path to mock JSON file containing upload data")
    args = parser.parse_args()

    print(f"[*] Analyzing uploaded files from {args.files}...")
    uploads = load_uploads(args.files)
    
    results = []
    for upload in uploads:
        filename = upload.get('filename')
        print(f"[*] Scanning: {filename}")
        
        findings = scan_file(upload)
        
        if findings:
            print(f"[!] Malicious traits found in {filename}. Generating secure code snippet...")
            snippet = ai_secure_upload_snippet(findings)
            results.append({
                "filename": filename,
                "status": "BLOCKED",
                "findings": findings,
                "ai_remediation": snippet
            })
        else:
            results.append({
                "filename": filename,
                "status": "ALLOWED",
                "findings": []
            })
            
    print("\n--- File Upload Audit Report ---")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
