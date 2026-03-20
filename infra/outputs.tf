output "cluster_name" {
  description = "GKE cluster name"
  value       = google_container_cluster.kbc.name
}

output "cluster_endpoint" {
  description = "GKE cluster endpoint"
  value       = google_container_cluster.kbc.endpoint
  sensitive   = true
}

output "cluster_ca_certificate" {
  description = "GKE cluster CA certificate"
  value       = google_container_cluster.kbc.master_auth[0].cluster_ca_certificate
  sensitive   = true
}

output "network_name" {
  description = "VPC network name"
  value       = google_compute_network.gke.name
}

output "waf_policy_id" {
  description = "Cloud Armor WAF policy self-link"
  value       = google_compute_security_policy.kbc_waf.self_link
}

output "platform_service_account_email" {
  description = "Platform service account email"
  value       = google_service_account.platform_sa.email
}

output "workload_identity_pool" {
  description = "Workload Identity pool for K8s service accounts"
  value       = "${var.project_id}.svc.id.goog"
}
