
import hashlib
import hmac
import secrets
import threading
import time

# Local learning simulation only.
# Challenges are stored in memory and disappear when the API restarts.

CHALLENGE_LIFETIME = 300  # 5 minutes
MAX_ATTEMPTS = 5

_challenges = {}
_challenge_lock = threading.Lock()


def create_challenge(user_id: str, purpose: str) -> str:
    """Create a one-time verification challenge."""

    if purpose not in {"login", "transfer", "admin_action"}:
        raise ValueError("Unsupported MFA purpose")

    challenge_id = secrets.token_urlsafe(32)
    code = f"{secrets.randbelow(1_000_000):06d}"

    code_hash = hashlib.sha256(code.encode("utf-8")).digest()

    with _challenge_lock:
        _challenges[challenge_id] = {
            "user_id": user_id,
            "purpose": purpose,
            "code_hash": code_hash,
            "demo_code": code,
            "expires_at": time.monotonic() + CHALLENGE_LIFETIME,
            "attempts": 0
        }

    # Display the code in the local development terminal only.
    # Never use this delivery method in production.
    print(
        f"[LOCAL MFA DEMO] {purpose} verification code "
        f"for {user_id}: {code}",
        flush=True
    )

    return challenge_id


def verify_challenge(
    challenge_id: str,
    user_id: str,
    purpose: str,
    submitted_code: str
) -> bool:
    """Verify and consume a one-time challenge."""

    with _challenge_lock:
        challenge = _challenges.get(challenge_id)

        if challenge is None:
            return False

        if (
            challenge["user_id"] != user_id
            or challenge["purpose"] != purpose
        ):
            return False

        if time.monotonic() > challenge["expires_at"]:
            _challenges.pop(challenge_id, None)
            return False

        if challenge["attempts"] >= MAX_ATTEMPTS:
            _challenges.pop(challenge_id, None)
            return False

        challenge["attempts"] += 1

        submitted_hash = hashlib.sha256(
            submitted_code.encode("utf-8")
        ).digest()

        if not hmac.compare_digest(
            challenge["code_hash"],
            submitted_hash
        ):
            if challenge["attempts"] >= MAX_ATTEMPTS:
                _challenges.pop(challenge_id, None)

            return False

        # A successful challenge can only be used once.
        _challenges.pop(challenge_id, None)
        return True


def get_demo_code(challenge_id: str) -> str | None:
    """Return the one-time code for this explicitly simulated academic demo."""
    with _challenge_lock:
        challenge = _challenges.get(challenge_id)
        return challenge.get("demo_code") if challenge else None
