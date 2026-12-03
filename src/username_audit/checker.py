from urllib.parse import quote

import requests


SITES = {
    "github": "https://github.com/{username}",
    "reddit": "https://www.reddit.com/user/{username}",
}


def check_username(username: str, timeout: int = 10) -> dict:
    """Check whether public profile URLs may exist for a username."""
    username = username.strip()

    if not username:
        raise ValueError("Username cannot be empty")

    results = {}

    for site, url_template in SITES.items():
        safe_username = quote(username, safe="")
        url = url_template.format(username=safe_username)

        try:
            response = requests.get(
                url,
                timeout=timeout,
                headers={
                    "User-Agent": "username-audit-tool/0.1"
                },
                allow_redirects=True,
            )

            results[site] = {
                "url": url,
                "status_code": response.status_code,
                "possible_match": response.status_code == 200,
            }

        except requests.RequestException as error:
            results[site] = {
                "url": url,
                "error": type(error).__name__,
                "possible_match": False,
            }

    return results
