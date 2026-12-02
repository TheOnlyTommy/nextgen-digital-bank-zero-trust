import os
import logging
import secrets
import time
from decimal import Decimal
from pathlib import Path

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Header,
)
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from application.api.models import TransferRequest
from application.api.security import (
    authenticate_demo_token,
    issue_session,
    require_role
)
from application.api.mfa import (
    create_challenge,
    verify_challenge,
    get_demo_code
)

app = FastAPI(
    title="NextGen Digital Bank — Zero Trust Demo",
    description="Interactive academic Zero Trust banking simulation",
    version="3.1.0"
)
app.mount("/static", StaticFiles(directory="application/static"), name="static")
DEMO_ACCESS_KEY = os.getenv("DEMO_ACCESS_KEY", "")

def check_demo_access(key):
    if not DEMO_ACCESS_KEY or not key or not secrets.compare_digest(
        key, DEMO_ACCESS_KEY
    ):
        raise HTTPException(status_code=403, detail="Invalid demo access key")
logging.basicConfig(
    filename="security/logs/security.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Fictional account data for local testing only.
accounts = {
    "100001": {
        "balance": Decimal("5000.00"),
        "owner": "customer-001"
    },
    "100002": {
        "balance": Decimal("2500.00"),
        "owner": "customer-002"
    }
}

# One-time step-up tokens, stored in memory.
STEP_UP_TOKENS = {}
STEP_UP_LIFETIME = 120


class LoginRequest(BaseModel):
    demo_token: str


class LoginVerificationRequest(BaseModel):
    demo_token: str
    challenge_id: str
    code: str


class StepUpVerificationRequest(BaseModel):
    challenge_id: str
    code: str


def consume_step_up(
    token: str | None,
    user_id: str,
    purpose: str
) -> bool:
    """Validate and consume a one-time sensitive-operation token."""

    if not token:
        return False

    proof = STEP_UP_TOKENS.pop(token, None)

    if proof is None:
        return False

    if proof["user_id"] != user_id:
        return False

    if proof["purpose"] != purpose:
        return False

    if time.monotonic() > proof["expires_at"]:
        return False

    return True


@app.get("/")
def home():
    return FileResponse("application/static/index.html")


# --------------------------------------------------
# LOGIN MFA
# --------------------------------------------------

@app.post("/auth/login")
def start_login(
    request: LoginRequest,
    x_demo_access_key: str | None = Header(default=None, alias="X-Demo-Access-Key")
):
    check_demo_access(x_demo_access_key)
    user = authenticate_demo_token(request.demo_token)

    challenge_id = create_challenge(
        user["customer_id"],
        "login"
    )

    logging.info(
        "Login MFA challenge created: user=%s",
        user["customer_id"]
    )

    return {
        "message": "Login verification required",
        "challenge_id": challenge_id,
        "demo_code": get_demo_code(challenge_id),
        "instructions": "Enter the one-time code shown here. This is a simulated academic MFA flow."
    }


@app.post("/auth/verify")
def verify_login(
    request: LoginVerificationRequest,
    x_demo_access_key: str | None = Header(default=None, alias="X-Demo-Access-Key")
):
    check_demo_access(x_demo_access_key)
    user = authenticate_demo_token(request.demo_token)

    verified = verify_challenge(
        request.challenge_id,
        user["customer_id"],
        "login",
        request.code
    )

    if not verified:
        logging.warning(
            "Login MFA verification failed: user=%s",
            user["customer_id"]
        )
        raise HTTPException(
            status_code=401,
            detail="Invalid, expired or exhausted verification challenge"
        )

    session_token = issue_session(user)

    return {
        "message": "Login MFA successful",
        "role": user["role"],
        "session_token": session_token,
        "session_duration_seconds": 1800
    }


# --------------------------------------------------
# STEP-UP MFA
# --------------------------------------------------

@app.post("/mfa/challenge")
def start_step_up(
    user: dict = Depends(require_role(["customer", "admin"]))
):
    if user["role"] == "customer":
        purpose = "transfer"
    else:
        purpose = "admin_action"

    challenge_id = create_challenge(
        user["customer_id"],
        purpose
    )

    logging.info(
        "Step-up MFA challenge created: user=%s purpose=%s",
        user["customer_id"],
        purpose
    )

    return {
        "message": "Additional verification required",
        "purpose": purpose,
        "challenge_id": challenge_id,
        "demo_code": get_demo_code(challenge_id),
        "instructions": "Enter the one-time code shown here. This is a simulated academic MFA flow."
    }


@app.post("/mfa/verify")
def complete_step_up(
    request: StepUpVerificationRequest,
    user: dict = Depends(require_role(["customer", "admin"]))
):
    if user["role"] == "customer":
        purpose = "transfer"
    else:
        purpose = "admin_action"

    verified = verify_challenge(
        request.challenge_id,
        user["customer_id"],
        purpose,
        request.code
    )

    if not verified:
        logging.warning(
            "Step-up MFA failed: user=%s purpose=%s",
            user["customer_id"],
            purpose
        )
        raise HTTPException(
            status_code=401,
            detail="Invalid, expired or exhausted verification challenge"
        )

    step_up_token = secrets.token_urlsafe(32)

    STEP_UP_TOKENS[step_up_token] = {
        "user_id": user["customer_id"],
        "purpose": purpose,
        "expires_at": time.monotonic() + STEP_UP_LIFETIME
    }

    logging.info(
        "Step-up MFA successful: user=%s purpose=%s",
        user["customer_id"],
        purpose
    )

    return {
        "message": "Additional verification successful",
        "purpose": purpose,
        "step_up_token": step_up_token,
        "expires_in_seconds": STEP_UP_LIFETIME
    }


# --------------------------------------------------
# CUSTOMER ACCOUNT ACCESS
# --------------------------------------------------

@app.get("/accounts/{account_id}")
def get_account(
    account_id: str,
    user: dict = Depends(require_role(["customer", "admin"]))
):
    if account_id not in accounts:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    account = accounts[account_id]

    if (
        user["role"] != "admin"
        and account["owner"] != user["customer_id"]
    ):
        logging.warning(
            "Unauthorized account access: customer=%s",
            user["customer_id"]
        )
        raise HTTPException(
            status_code=403,
            detail="You are not authorized to access this account"
        )

    logging.info(
        "Account access granted: customer=%s account=%s",
        user["customer_id"],
        account_id
    )

    return {
        "account_id": account_id,
        "balance": str(account["balance"]),
        "currency": "NGN"
    }


# --------------------------------------------------
# TRANSFERS — CUSTOMER/ADMIN + STEP-UP MFA
# --------------------------------------------------

@app.post("/transfers")
def create_transfer(
    transfer: TransferRequest,
    user: dict = Depends(require_role(["customer", "admin"])),
    step_up_token: str | None = Header(
        default=None,
        alias="X-Step-Up-Token"
    )
):
    if transfer.source_account == transfer.destination_account:
        raise HTTPException(
            status_code=400,
            detail="Source and destination must differ"
        )

    if transfer.source_account not in accounts:
        raise HTTPException(
            status_code=404,
            detail="Source account not found"
        )

    if transfer.destination_account not in accounts:
        raise HTTPException(
            status_code=404,
            detail="Destination account not found"
        )

    source = accounts[transfer.source_account]
    destination = accounts[transfer.destination_account]

    if (
        user["role"] != "admin"
        and source["owner"] != user["customer_id"]
    ):
        logging.warning(
            "Unauthorized transfer attempt: customer=%s",
            user["customer_id"]
        )
        raise HTTPException(
            status_code=403,
            detail="You are not authorized to use this source account"
        )

    if transfer.amount > Decimal("1000.00"):
        raise HTTPException(
            status_code=400,
            detail="Demo transfer limit exceeded"
        )

    if source["balance"] < transfer.amount:
        raise HTTPException(
            status_code=400,
            detail="Insufficient funds"
        )

    if not consume_step_up(
        step_up_token,
        user["customer_id"],
        "transfer"
    ):
        raise HTTPException(
            status_code=403,
            detail="Valid transfer step-up verification required"
        )

    source["balance"] -= transfer.amount
    destination["balance"] += transfer.amount

    logging.info(
        "Simulated transfer completed: customer=%s amount=%s",
        user["customer_id"],
        transfer.amount
    )

    return {
        "status": "success",
        "message": "Simulated transfer completed"
    }


# --------------------------------------------------
# SENSITIVE ADMIN ACTION — STEP-UP MFA
# --------------------------------------------------

@app.post("/admin/maintenance-check")
def admin_maintenance_check(
    user: dict = Depends(require_role(["admin"])),
    step_up_token: str | None = Header(
        default=None,
        alias="X-Step-Up-Token"
    )
):
    if not consume_step_up(
        step_up_token,
        user["customer_id"],
        "admin_action"
    ):
        raise HTTPException(
            status_code=403,
            detail="Valid admin step-up verification required"
        )

    logging.info(
        "Admin maintenance check completed: admin=%s",
        user["customer_id"]
    )

    return {
        "status": "success",
        "message": "Simulated administrative check completed"
    }


# --------------------------------------------------
# READ-ONLY AUDIT ACCESS
# --------------------------------------------------

@app.get("/audit/events")
def get_audit_events(
    user: dict = Depends(require_role(["admin", "auditor"]))
):
    events = [
        "Customer authentication completed",
        "MFA verification successful",
        "Role-based account access evaluated"
    ]

    return {
        "role": user["role"],
        "count": len(events),
        "events": events
    }

    try:
        with log_file.open("r", encoding="utf-8") as file:
            events = file.readlines()[-50:]

        return {
            "role": user["role"],
            "count": len(events),
            "events": [event.rstrip() for event in events]
        }

    except OSError:
        logging.exception("Unable to read audit events")
        raise HTTPException(
            status_code=500,
            detail="Unable to read audit events"
        )
