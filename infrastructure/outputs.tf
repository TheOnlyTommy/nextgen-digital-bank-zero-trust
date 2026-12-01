
output "vpc_network_name" {
  description = "Banking VPC name"
  value       = google_compute_network.bank_network.name
}

output "application_subnet_name" {
  description = "Application subnet name"
  value       = google_compute_subnetwork.application_subnet.name
}

output "data_subnet_name" {
  description = "Private data subnet name"
  value       = google_compute_subnetwork.data_subnet.name
}

output "admin_subnet_name" {
  description = "Administrative subnet name"
  value       = google_compute_subnetwork.admin_subnet.name
}

output "application_service_account_email" {
  description = "Application runtime service account email"
  value       = google_service_account.bank_app_runtime.email
}

output "admin_activity_metric_name" {
  description = "Cloud Logging metric for administrative activity"
  value       = google_logging_metric.admin_activity_events.name
}

output "kms_keyring_name" {
  description = "NextGen Digital Bank encryption key ring"
  value       = google_kms_key_ring.bank_keyring.name
}

output "kms_crypto_key_name" {
  description = "NextGen Digital Bank encryption key"
  value       = google_kms_crypto_key.bank_data_key.name
}

output "database_secret_name" {
  description = "Secret Manager database credential container"
  value       = google_secret_manager_secret.bank_database_secret.secret_id
}
