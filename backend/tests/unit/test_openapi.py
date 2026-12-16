import json

import pytest

from app.openapi import main


def test_prints_the_openapi_schema(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    schema = json.loads(capsys.readouterr().out)
    assert schema["info"]["title"] == "Secret Santa API"
    # Operation ids name the generated frontend client functions (`useHealth`).
    assert schema["paths"]["/api/health"]["get"]["operationId"] == "health"
