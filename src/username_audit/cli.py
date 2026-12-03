import argparse
import html
import json
from pathlib import Path

from .checker import check_username


def create_html_report(username: str, results: dict) -> str:
    rows = []

    for site, data in results.items():
        url = html.escape(data.get("url", ""), quote=True)
        status = html.escape(str(data.get("status_code", "N/A")))
        match = "Possible match" if data.get("possible_match") else "No possible match"

        rows.append(
            f"<tr><td>{html.escape(site)}</td>"
            f"<td><a href=\"{url}\" target=\"_blank\" rel=\"noopener\">"
            f"Open profile URL</a></td>"
            f"<td>{status}</td><td>{match}</td></tr>"
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Username Audit Report</title>
<style>
body {{ font-family: sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 0.6rem; text-align: left; }}
th {{ background: #f2f2f2; }}
.note {{ color: #555; }}
</style>
</head>
<body>
<h1>Username Audit Report</h1>
<p><strong>Username:</strong> {html.escape(username)}</p>
<p class="note">Results are possible public matches only. They do not confirm account ownership.</p>
<table>
<thead><tr><th>Site</th><th>URL</th><th>Status</th><th>Result</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody>
</table>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check possible public username profiles."
    )
    parser.add_argument("username", help="Username to check")
    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        help="Request timeout in seconds (default: 10)",
    )
    parser.add_argument(
        "--html",
        metavar="FILE",
        help="Save an HTML report to FILE",
    )
    parser.add_argument(
        "--json",
        dest="json_file",
        metavar="FILE",
        help="Save a JSON report to FILE",
    )
    args = parser.parse_args()

    try:
        results = check_username(args.username, timeout=args.timeout)
    except ValueError as error:
        parser.error(str(error))

    print(json.dumps(results, indent=2))

    if args.json_file:
        json_path = Path(args.json_file)
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(
            json.dumps(results, indent=2),
            encoding="utf-8",
        )
        print(f"JSON report saved to: {args.json_file}")

    if args.html:
        report = create_html_report(args.username, results)
        Path(args.html).write_text(report, encoding="utf-8")
        print(f"\nHTML report saved to: {args.html}")


if __name__ == "__main__":
    main()
