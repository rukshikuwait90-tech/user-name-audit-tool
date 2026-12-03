import argparse
import json

from .checker import check_username


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check possible public username profiles."
    )
    parser.add_argument(
        "username",
        help="Username to check",
    )
    args = parser.parse_args()

    try:
        results = check_username(args.username)
    except ValueError as error:
        parser.error(str(error))

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
