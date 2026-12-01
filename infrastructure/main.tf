
terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 7.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# 1. Main banking VPC

resource "google_compute_network" "bank_network" {
  name                    = "nextgen-bank-vpc"
  auto_create_subnetworks = false

  description = "Custom VPC for NextGen Digital Bank Zero Trust lab"
}

# 2. Application subnet

resource "google_compute_subnetwork" "application_subnet" {
  name          = "nextgen-application-subnet"
  ip_cidr_range = "10.20.10.0/24"
  region        = var.region
  network       = google_compute_network.bank_network.id

  description = "Application workloads subnet"
}

# 3. Private data subnet

resource "google_compute_subnetwork" "data_subnet" {
  name          = "nextgen-private-data-subnet"
  ip_cidr_range = "10.20.20.0/24"
  region        = var.region
  network       = google_compute_network.bank_network.id

  description = "Private data workloads subnet"
}

# 4. Administrative subnet

resource "google_compute_subnetwork" "admin_subnet" {
  name          = "nextgen-admin-subnet"
  ip_cidr_range = "10.20.30.0/24"
  region        = var.region
  network       = google_compute_network.bank_network.id

  description = "Restricted administrative workloads subnet"
}

# 5. Deny public SSH and RDP access to tagged workloads

resource "google_compute_firewall" "deny_public_admin_access" {
  name      = "nextgen-deny-public-admin"
  network   = google_compute_network.bank_network.id
  direction = "INGRESS"
  priority  = 1000

  description = "Block public SSH and RDP access to protected workloads"

  source_ranges = ["0.0.0.0/0"]
  target_tags   = ["bank-workload"]

  deny {
    protocol = "tcp"
    ports    = ["22", "3389"]
  }
}

# 6. Application runtime service identity

resource "google_service_account" "bank_app_runtime" {
  account_id   = "bank-app-runtime"
  display_name = "NextGen Bank Application Runtime"
  description  = "Dedicated identity for NextGen Digital Bank application workloads"
}

# 7. Track administrative activity through Cloud Logging

resource "google_logging_metric" "admin_activity_events" {
  name        = "nextgen-admin-activity-events"
  description = "Tracks administrative audit log events for NextGen Digital Bank"

  filter = "logName=\"projects/${var.project_id}/logs/cloudaudit.googleapis.com%2Factivity\""

  metric_descriptor {
    metric_kind  = "DELTA"
    value_type   = "INT64"
    unit         = "1"
    display_name = "NextGen Administrative Activity Events"
  }
}

# 8. Cloud KMS key ring

resource "google_kms_key_ring" "bank_keyring" {
  name     = "nextgen-bank-keyring"
  location = var.region
}

# 9. Customer-managed encryption key

resource "google_kms_crypto_key" "bank_data_key" {
  name            = "nextgen-bank-data-key"
  key_ring        = google_kms_key_ring.bank_keyring.id
  rotation_period = "7776000s"
  purpose         = "ENCRYPT_DECRYPT"

  lifecycle {
    prevent_destroy = true
  }
}

# 10. Secret Manager container for application credentials

resource "google_secret_manager_secret" "bank_database_secret" {
  secret_id = "nextgen-bank-database-credentials"

  replication {
    auto {}
  }

  labels = {
    application = "nextgen-bank"
    environment = "lab"
    purpose     = "database-credentials"
  }
}
