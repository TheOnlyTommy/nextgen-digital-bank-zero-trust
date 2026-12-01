from fastapi import HTTPException
from application.api.identity import verify_identity_token

try:
    verify_identity_token("invalid-demo-token")
    print("Unexpected acceptance")
except HTTPException as error:
    print("Rejected invalid token:", error.status_code)
