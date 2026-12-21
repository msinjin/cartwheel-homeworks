import pytest
from fastapi import HTTPException


def test_session_creation_rejects_claimed_role_mismatch(world):
    from server import app as server_app

    with pytest.raises(HTTPException) as error:
        server_app.create_session(
            server_app.SessionCreate(user_id=9002, role="shopper")
        )

    assert error.value.status_code == 403


def test_token_cannot_authorize_different_session(world):
    from server import app as server_app

    server_app._SESSIONS.clear()
    first = server_app.create_session(
        server_app.SessionCreate(user_id=1, role="shopper")
    )
    second = server_app.create_session(
        server_app.SessionCreate(user_id=2, role="shopper")
    )

    with pytest.raises(HTTPException) as error:
        server_app._authorize(
            second["session_id"],
            f"Bearer {first['token']}",
        )

    assert error.value.status_code == 403
