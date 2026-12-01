
# NextGen Digital Bank
## Zero Trust Network Design

### 1. Public Access Zone
Purpose: Customer-facing banking services.

### 2. Application Zone
Purpose: Banking APIs and application processing.

### 3. Private Data Zone
Purpose: Customer records and transaction data.

### 4. Administrative Zone
Purpose: Restricted employee and security administration.

## Security Principles

- Deny access by default.
- Enforce least privilege.
- Authenticate every user.
- Restrict communication between zones.
- Encrypt sensitive information.
- Record and monitor access events.

## Project Status
Architecture design: In progress
Cloud deployment: Not started

# NextGen Digital Bank
## Zero Trust Network Architecture

### 1. Project Overview

NextGen Digital Bank is a fictional digital banking environment designed to demonstrate Zero Trust security principles using Google Cloud Platform.

### 2. Security Objectives

- Protect customer information.
- Restrict unauthorized access.
- Enforce least-privilege permissions.
- Segment network resources.
- Monitor access and security events.
- Protect sensitive data through encryption.

### 3. Four Logical Security Zones

#### Zone 1: Public Access
Purpose: Provide secure customer access to banking services.

Planned controls:
- HTTPS access.
- Identity verification.
- Web application protection.
- Controlled entry to application services.

#### Zone 2: Application
Purpose: Host banking application services and APIs.

Planned controls:
- Restricted service communication.
- IAM permissions.
- Application-level authentication.
- Security logging.

#### Zone 3: Private Data
Purpose: Protect customer records and simulated transaction data.

Planned controls:
- Private database connectivity.
- Encryption at rest and in transit.
- Restricted database permissions.
- Secret management.

#### Zone 4: Administrative
Purpose: Provide restricted access for authorized administrators.

Planned controls:
- Multi-factor authentication.
- Least-privilege IAM roles.
- Auditing and monitoring.
- Restricted administrative access.

### 4. Planned Google Cloud Services

| Security function | Google Cloud service |
|---|---|
| Network segmentation | VPC |
| Identity and access | Cloud IAM |
| Application protection | Cloud Armor |
| Secure administrative access | Identity-Aware Proxy |
| Secret storage | Secret Manager |
| Encryption key management | Cloud KMS |
| Database | Cloud SQL |
| Audit and monitoring | Cloud Logging and Monitoring |

### 5. Zero Trust Principles

1. Verify explicitly.
2. Use least-privilege access.
3. Assume no implicit trust based on network location.
4. Monitor access continuously.
5. Protect data through encryption.
6. Segment systems and services.

### 6. Project Status

- [x] Google Cloud project created and verified.
- [x] Google Cloud CLI installed.
- [x] Google account authenticated.
- [x] Project selected.
- [x] Local project folders created.
- [ ] Architecture documentation completed.
- [ ] Terraform configuration validated.
- [ ] Network security controls designed.
- [ ] Cloud deployment.

### 7. Project Safety

This is an educational simulation. Only fictional customer information and simulated transactions will be used. No real banking systems or customer accounts will be accessed.

## 8. Network Addressing and Segmentation

### Virtual Private Cloud

Name: nextgen-bank-vpc

Network type: Custom VPC

### Network Zones

| Zone | Network range | Purpose |
|---|---|---|
| Public access | External entry layer | Customer HTTPS access |
| Application | 10.20.10.0/24 | Banking application workloads |
| Private data | 10.20.20.0/24 | Private data-access workloads |
| Administration | 10.20.30.0/24 | Restricted management workloads |

### Access Control Policy

1. Deny unauthorized access by default.
2. Allow customer HTTPS traffic only through the approved public entry point.
3. Restrict application access to approved services.
4. Permit data access only from authorized application identities and workloads.
5. Restrict administrative access to authorized personnel.
6. Log and monitor relevant network and identity events.

### Network Security Design

- Custom VPC with manually configured subnets.
- No direct public IP addresses on private workloads by default.
- Least-privilege firewall rules.
- IAM-based access control.
- Centralized security logging.
- Encrypted communication.

### Implementation Status

Network addressing plan: Designed
VPC deployment: Not started
Subnet deployment: Not started
Firewall rules: Not started

## 9. Terraform Infrastructure Design

The initial network infrastructure has been defined using Terraform.

### Resources Defined

- One custom-mode Virtual Private Cloud.
- One application subnet.
- One private data subnet.
- One administrative subnet.

### Network Configuration

- VPC: nextgen-bank-vpc
- Region: europe-west2
- Application CIDR: 10.20.10.0/24
- Data CIDR: 10.20.20.0/24
- Administration CIDR: 10.20.30.0/24

### Deployment Status

Terraform configuration: Prepared
Terraform validation: Pending
Cloud resource deployment: Not started

## 10. Firewall and Network Security Policy

### Security Objective

Protect banking workloads against unauthorized network access.

### Firewall Strategy

- Use deny-by-default ingress controls.
- Block public SSH access.
- Block public RDP access.
- Avoid unrestricted internal traffic.
- Permit application-to-data communication only when required.
- Apply network tags to relevant Compute Engine workloads.

### Initial Firewall Rule

Rule name: nextgen-deny-public-admin

Direction: INGRESS

Priority: 1000

Source: 0.0.0.0/0

Target tag: bank-workload

Denied protocols:
- TCP port 22
- TCP port 3389

### Important Security Considerations

- Firewall rules do not replace IAM.
- Subnet separation alone does not enforce access control.
- Firewall rules apply only to supported resources and matching targets.
- Application identities and service-level authorization must also be enforced.

### Implementation Status

Firewall configuration: Prepared
Terraform validation: Pending
Cloud deployment: Not started


## 11. Identity and Access Management

### Objective

Implement identity-based access control for NextGen Digital Bank.

### Identity Categories

1. Cloud administrator
   - Manages infrastructure.
   - Uses restricted administrative permissions.
   - Requires multi-factor authentication where supported.

2. Application runtime identity
   - Dedicated Google Cloud service account.
   - Used by approved application workloads.
   - Receives only necessary permissions.

3. Security auditor
   - Reviews relevant security logs.
   - Uses read-only permissions where appropriate.

### IAM Security Principles

- Apply least privilege.
- Avoid shared administrator accounts.
- Avoid unnecessary Owner and Editor roles.
- Prefer dedicated service identities.
- Avoid downloadable service-account keys.
- Review permissions regularly.
- Monitor administrative activity.

### Implementation Status

Application service account configuration: Prepared
IAM role assignments: Pending
Human administrator access review: Pending
Cloud deployment: Not started

## 12. Security Monitoring and Audit Logging

### Objective

Establish visibility into administrative activities and relevant security events.

### Monitoring Services

1. Cloud Audit Logs
   - Records administrative activities.
   - Supports investigation and accountability.
   - Data Access logging will be reviewed separately.

2. Cloud Logging
   - Collects and stores project logs.
   - Supports log filtering and log-based metrics.
   - Provides a central location for audit visibility.

3. Cloud Monitoring
   - Supports metrics and dashboards.
   - Enables alerting on selected conditions.
   - Helps monitor service health.

4. Security Command Center
   - Supports security posture management.
   - Provides security findings according to available service features.

### Initial Monitoring Use Case

Metric name: nextgen-admin-activity-events

Purpose: Count administrative Cloud Audit Log entries.

Log source: Cloud Audit Logs — Admin Activity.

### Planned Security Alerts

- Unexpected administrative changes.
- Unusual permission changes.
- Changes to network security configuration.
- Unexpected service account modifications.

### Cost and Privacy Considerations

- Review log ingestion and retention costs.
- Enable Data Access audit logs selectively.
- Avoid collecting unnecessary sensitive customer information.
- Apply appropriate access restrictions to logs.

### Implementation Status

Monitoring metric configuration: Prepared
Terraform validation: Pending
Cloud deployment: Not started
Alert policies: Planned
Security dashboards: Planned

## 13. Data Protection and Encryption

### Objective

Protect simulated banking information against unauthorized disclosure and access.

### Data Protection Services

1. Cloud SQL
   - Planned storage for simulated customer records.
   - Planned storage for simulated transaction records.
   - Private connectivity and restricted access.

2. Cloud KMS
   - Centralized encryption key management.
   - Customer-managed encryption key design.
   - Planned 90-day key rotation.
   - Protection against accidental key deletion.

3. Secret Manager
   - Secure storage for application credentials.
   - Controlled access to secret versions.
   - Avoid hardcoding credentials in source code.

### Encryption Strategy

- Protect data at rest.
- Protect data in transit using encrypted connections.
- Apply appropriate access permissions.
- Separate encryption key administration from application access.
- Review key rotation and recovery procedures.

### Data Classification

| Classification | Example | Protection |
|---|---|---|
| Confidential | Simulated customer records | Restricted database access |
| Sensitive | Application credentials | Secret Manager |
| Security-critical | Encryption keys | Cloud KMS |
| Internal | Architecture documentation | Controlled repository access |

### Implementation Status

KMS key ring configuration: Prepared
Encryption key configuration: Prepared
Secret Manager configuration: Prepared
Cloud SQL deployment: Not started
Cloud deployment: Not started

### Security Restrictions

Only fictional customer information will be used. No actual banking credentials or customer information will be stored in this laboratory.
## 14. Application and API Security

The NextGen Digital Bank lab includes a simulated Python banking API.

Security controls demonstrated:

- Request validation using Pydantic.
- Authentication checks using demonstration bearer tokens.
- Role-based authorization.
- Simulated transfer amount limits.
- Account existence and balance checks.
- Security event logging.
- Fictional customer and account data.

The API is hosted locally for development and testing.

Production considerations include secure identity federation, customer-specific
authorization, persistent transactional storage, idempotency, rate limiting,
TLS, secret management, and centralized audit monitoring.
## 15. Security Testing, Access Control and Audit Verification

The application implements customer-specific access control.

Security controls tested:

- Bearer-token authentication.
- Role-based access control.
- Customer-specific account ownership.
- Unauthorized account access restrictions.
- Source-account ownership verification for transfers.
- Simulated transaction limits.
- Security event logging.

Expected results:

- Authorized account access: HTTP 200.
- Unauthorized customer account access: HTTP 403.
- Missing or invalid authentication: HTTP 401.
- Successful security events are recorded in the local audit log.

All accounts and transactions use fictional demonstration data.
## 16. Security Monitoring and Threat Detection

A local Python-based monitoring component was developed.

Detection capabilities:

- Failed authentication event monitoring.
- Unauthorized account access detection.
- Unauthorized transfer attempt detection.
- Timestamped security alerts.
- Local security alert storage.

Monitoring components:

- security/logs/security.log
- security/monitoring/detector.py
- security/monitoring/alerts.log

The monitoring component supports basic defensive security
event analysis for the simulated banking API.
## 17. Security Operations Centre Dashboard

A local security monitoring dashboard was developed using Streamlit
and Pandas.

Dashboard capabilities:

- Total security event visualization.
- Failed authentication monitoring.
- Unauthorized account access monitoring.
- Unauthorized transfer event monitoring.
- Successful account access monitoring.
- Recorded security alert display.
- Recent security event review.
- Event category filtering.

Technology stack:

- Python
- Streamlit
- Pandas
- Local application security logs

The dashboard provides a visual interface for reviewing
security activity within the simulated banking environment.
## 18. Advanced Security Analytics and Automated Alerting

The monitoring system was extended with a Python-based
security analytics engine.

Implemented capabilities:

- Ten-minute event analysis window.
- Failed authentication threshold detection.
- Unauthorized account access detection.
- Unauthorized transfer event detection.
- Medium, High and Critical alert classification.
- Timestamped alert recording.
- Security event categorization.

The analytics engine reads the local security log and
writes qualifying alerts to the monitoring alert file.

The system is a local educational detection prototype.
