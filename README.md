# Malicious File Upload Blocker: Secure File Upload Validation Sketch

A small Python simulation of upload triage. It reads a JSON list of simulated uploads with filename, reported MIME type, and magic MIME type, applies three checks, marks files BLOCKED or ALLOWED, and asks a model for a secure Flask upload snippet for blocked files.

Full write-up: https://muhammadrauf.com/secure-file-upload-validation-python/

## Honest scope, read first

This is a denylist over supplied labels, not production upload validation. Nobody reads a single file byte: reported_mime and magic_mime arrive as strings in the input record, so consistently lying labels pass. Only ten extensions are blocked, so SVG, HTML, .htaccess, .aspx, .php7, a trailing dot after php, path traversal names, archives, unknown extensions, and even an empty record all come back ALLOWED. A BLOCKED verdict still exits with code zero. Input shape is not validated: a JSON object, a list of strings, or non-string fields crash with AttributeError. No sample uploads file ships with the repository. The model name is hardcoded and dated, the dependency is unpinned, and findings text is interpolated into the prompt. Live model behaviour was not verified in the 2026-12-27 check; fake model replies forced API error and empty choices, both of which degrade into the remediation field instead of crashing. Do not copy this logic into a real upload form. Production validation needs an extension allowlist, magic byte detection from real bytes, a server generated storage name, storage outside the web root, and size limits.

## Features

- Dangerous extension denylist with lowercased filename matching
- Reported versus magic MIME spoofing check
- Expected MIME lookup for png, jpg, jpeg, gif, txt, and pdf
- JSON audit report with BLOCKED or ALLOWED per file
- Model generated secure upload snippet for blocked files, degrading gracefully when unavailable
- One unit test covering obfuscated image, dangerous extension, and good JPEG

## Installation

```bash
git clone https://github.com/muhammadrauf786/Malicious-File-Upload-Blocker.git
cd Malicious-File-Upload-Blocker
pip install -r requirements.txt
python src/upload_blocker.py --files mock_uploads.json
```

Write your own JSON list; each record needs filename, reported_mime, and magic_mime. Set OPENAI_API_KEY for a live snippet. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified: SVG, HTML, .htaccess, .aspx, .php7, trailing dot, traversal name, unknown extension, and empty record all ALLOWED; uppercase PHP blocked; blocked verdict exits zero; object input and string list crash; missing file exits one; missing flag exits two.

## Limitations

- Denylist, not allowlist: unknown types pass by default
- Labels only, no real file bytes are read
- No path, size, archive, or re-encoding checks
- Blocked verdict exits zero, input shape unvalidated
- Hardcoded dated model, unpinned dependency, no sample input

## Contributing

See CONTRIBUTING.md. Allowlist inversion and real magic byte detection come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
