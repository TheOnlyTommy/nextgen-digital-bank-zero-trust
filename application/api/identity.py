import os

import firebase_admin
from firebase_admin import auth
from fastapi import HTTPException


def initialize_identity():
    """Initialize Firebase Admin using the configured runtime identity."""

    project_id = os.getenv("IDENTITY_PROJECT_ID")

    if not project_id:
        raise RuntimeError("IDENTITY_PROJECT_ID is not configured")

    try:
        return firebase_admin.get_app()
    except ValueError:
        return firebase_admin.initialize_app(
            options={"projectId": project_id}
        )


def verify_identity_token(token: str) -> dict:
    """Verify an identity-provider ID token."""

    app = initialize_identity()

    try:
        return auth.verify_id_token(
            token,
            app=app,
            check_revoked=True
        )

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired identity token"
        )
