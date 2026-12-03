# User Name Audit Tool

A privacy-focused tool for checking possible public username footprints across online platforms.

## Purpose

This tool checks whether public profile URLs may exist for a username. It is intended for personal digital-footprint reviews and authorized security research.

## Installation

```bash
git clone https://github.com/rukshikuwait90-tech/user-name-audit-tool.git
cd user-name-audit-tool
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

```bash
PYTHONPATH=src python -m username_audit.cli YOUR_USERNAME

# Save an HTML report
PYTHONPATH=src python -m username_audit.cli YOUR_USERNAME --html reports/report.html
```

## Testing

```bash
python -m pip install pytest
PYTHONPATH=src pytest -q
```

## Limitations

A possible_match result is only an HTTP-based indication. It does not confirm account ownership or identify a person. False positives may occur because of redirects, login pages, rate limits, and anti-bot systems.

## Responsible Use

Use this tool only for your own usernames or targets where you have explicit permission. Do not collect passwords, cookies, session tokens, or private account data. Respect privacy, laws, rate limits, and platform terms of service.

## License

This project is released under the MIT License. See the LICENSE file for details.
