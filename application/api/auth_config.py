import os

# Identity Platform configuration.
# Set these values through the deployment environment.
IDENTITY_PROJECT_ID = os.getenv("IDENTITY_PROJECT_ID")

if not IDENTITY_PROJECT_ID:
    raise RuntimeError(
        "IDENTITY_PROJECT_ID environment variable is not configured"
    )
