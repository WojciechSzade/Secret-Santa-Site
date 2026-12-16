"""Print the OpenAPI schema: `uv run python -m app.openapi`.

The frontend generates its typed API client from this output.
"""

import json

from app.main import app


def main() -> None:
    print(json.dumps(app.openapi(), indent=2))


if __name__ == "__main__":
    main()
