# Contributing

Thanks for your interest in the Malicious File Upload Blocker.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for validation logic changes.
- Allowlist behaviour and real byte detection come before new checks.
- Never commit API keys or real uploaded files.
- Add tests with forced upload records, including bypass shapes.
