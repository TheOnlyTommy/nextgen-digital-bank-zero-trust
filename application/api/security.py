

import logging
import secrets
import time

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security_scheme = HTTPBearer(auto_error=False)

# Fictional first-factor credentials for local testing only.
DEMO_USERS = {
    "demo-customer-token": {
        "role": "customer",
        "customer_id": "customer-001"
    },
    "demo-second-customer-token": {
        "role": "customer",
        "customer_id": "customer-002"
    },
    "demo-admin-token": {
        "role": "admin",
        "customer_id": "admin-001"
    },
    "demo-auditor-token": {
        "role": "auditor",
        "customer_id": "auditor-001"
    }
}

# Temporary authenticated sessions created after login MFA.
SESSIONS = {}
SESSION_LIFETIME = 1800  # 30 minutes


def authenticate_demo_token(token: str):
    """Validate a fictional first-factor credential."""
    user = DEMO_USERS.get(token)

    if user is None:
        logging.warning("Invalid demonstration login credential")
        raise HTTPException(
            status_code=401,
            detail="Invalid demonstration credentials"
        )

    return user.copy()


def issue_session(user: dict) -> str:
    """Create a temporary session after successful login MFA."""
    session_token = secrets.token_urlsafe(32)

    SESSIONS[session_token] = {
        "role": user["role"],
        "customer_id": user["customer_id"],
        "expires_at": time.monotonic() + SESSION_LIFETIME
    }

    logging.info(
        "Login MFA successful: role=%s customer=%s",
        user["role"],
        user["customer_id"]
    )

    return session_token


def require_role(allowed_roles: list[str]):
    def checker(
        credentials: HTTPAuthorizationCredentials | None = Depends(
            security_scheme
        )
    ):
        if credentials is None:
            raise HTTPException(
                status_code=401,
                detail="Authentication required"
            )

        session = SESSIONS.get(credentials.credentials)

        if session is None:
            raise HTTPException(
                status_code=401,
                detail="Valid MFA-authenticated session required"
            )

        if time.monotonic() > session["expires_at"]:
            SESSIONS.pop(credentials.credentials, None)
            raise HTTPException(
                status_code=401,
                detail="Session expired. Please authenticate again."
            )

        if session["role"] not in allowed_roles:
            logging.warning(
                "Authorization denied: role=%s",
                session["role"]
            )
            raise HTTPException(
                status_code=403,
                detail="Insufficient permissions"
            )

        return {
            "role": session["role"],
            "customer_id": session["customer_id"]
        }

    return checker
