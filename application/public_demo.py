from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="NextGen Digital Bank - Academic Demo",
    description="Read-only academic demonstration of Zero Trust Architecture.",
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>NextGen Digital Bank</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 850px;
                margin: 60px auto;
                padding: 20px;
                background: #f4f6f8;
                color: #202b3c;
            }
            main {
                background: white;
                padding: 35px;
                border-radius: 12px;
            }
            h1 { color: #174a78; }
            a { color: #1769aa; }
        </style>
    </head>
    <body>
        <main>
            <h1>NextGen Digital Bank</h1>
            <h2>Zero Trust Architecture</h2>
            <p>
                An academic project demonstrating identity-based
                access control, multi-factor authentication,
                role-based authorization and security monitoring.
            </p>
            <p>This is a read-only educational demonstration.</p>
            <p><a href="/health">Application health</a></p>
            <p><a href="/project">Project information</a></p>
        </main>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "NextGen Digital Bank Academic Demo",
        "mode": "read-only"
    }


@app.get("/project")
def project():
    return {
        "project": "NextGen Digital Bank",
        "architecture": "Zero Trust Architecture",
        "purpose": "Academic demonstration",
        "features": [
            "Identity-based access control",
            "Multi-factor authentication prototype",
            "Role-based access control",
            "Step-up verification prototype",
            "Security monitoring prototype"
        ],
        "deployment_scope": "Public read-only demonstration",
        "limitations": [
            "No real banking transactions",
            "No real customer data",
            "Cloud identity integration not validated",
            "Original banking API is not exposed"
        ]
    }
