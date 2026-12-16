"""Print the OpenAPI schema: `uv run python -m app.openapi`.

The frontend generates its typed API client from this output.
"""

import json

from app.main import app

if __name__ == "__main__":
    print(json.dumps(app.openapi(), indent=2))
