terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.10"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 5.10"
    }
  }

  backend "gcs" {
    bucket = "kbc-terraform-state-sheffield"
    prefix = "gke-service-mesh/terraform.tfstate"
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

provider "google-beta" {
  project = var.project_id
  region  = var.region
}

locals {
  cluster_name = "gke-${var.environment}-kbc-platform"
  common_labels = {
    environment = var.environment
    managed_by  = "terraform"
    team        = "platform-engineering"
    project     = "kbc-sheffield"
  }
}

# VPC Network
resource "google_compute_network" "gke" {
  name                    = "vpc-gke-${var.environment}"
  auto_create_subnetworks = false
  project                 = var.project_id
}

resource "google_compute_subnetwork" "gke_nodes" {
  name          = "snet-gke-nodes-${var.environment}"
  ip_cidr_range = "10.0.0.0/20"
  region        = var.region
  network       = google_compute_network.gke.id
  project       = var.project_id

  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = "10.16.0.0/14"
  }

  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = "10.20.0.0/20"
  }

  private_ip_google_access = true
}

# GKE Cluster with Istio/Anthos Service Mesh support
resource "google_container_cluster" "kbc" {
  provider = google-beta
  name     = local.cluster_name
  location = var.region
  project  = var.project_id

  remove_default_node_pool = true
  initial_node_count       = 1
  network                  = google_compute_network.gke.name
  subnetwork               = google_compute_subnetwork.gke_nodes.name

  # Private cluster for security
  private_cluster_config {
    enable_private_nodes    = true
    enable_private_endpoint = false
    master_ipv4_cidr_block  = "172.16.0.0/28"
  }

  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
  }

  # Workload Identity
  workload_identity_config {
    workload_pool = "${var.project_id}.svc.id.goog"
  }

  # Networking — VPC-native, Dataplane V2
  datapath_provider = "ADVANCED_DATAPATH"

  # Anthos Service Mesh / Istio
  addons_config {
    http_load_balancing {
      disabled = false
    }
    gce_persistent_disk_csi_driver_config {
      enabled = true
    }
  }

  # Release channel
  release_channel {
    channel = "REGULAR"
  }

  # Maintenance window
  maintenance_policy {
    recurring_window {
      start_time = "2024-01-01T02:00:00Z"
      end_time   = "2024-01-01T06:00:00Z"
      recurrence = "FREQ=WEEKLY;BYDAY=SA,SU"
    }
  }

  resource_labels = local.common_labels

  deletion_protection = false
}

# GKE Node Pool — Platform workloads
resource "google_container_node_pool" "platform" {
  name       = "platform-pool"
  cluster    = google_container_cluster.kbc.name
  location   = var.region
  project    = var.project_id
  node_count = var.node_count

  autoscaling {
    min_node_count = 2
    max_node_count = 10
  }

  node_config {
    machine_type = var.node_machine_type
    disk_size_gb = 100
    disk_type    = "pd-ssd"

    workload_metadata_config {
      mode = "GKE_METADATA"
    }

    shielded_instance_config {
      enable_secure_boot          = true
      enable_integrity_monitoring = true
    }

    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform",
    ]

    labels = local.common_labels
    metadata = {
      disable-legacy-endpoints = "true"
    }
  }

  management {
    auto_repair  = true
    auto_upgrade = true
  }
}

# Cloud Armor WAF Security Policy
resource "google_compute_security_policy" "kbc_waf" {
  name    = "kbc-waf-policy-${var.environment}"
  project = var.project_id

  # OWASP Top 10 protection
  rule {
    action   = "deny(403)"
    priority = 1000
    match {
      expr {
        expression = "evaluatePreconfiguredExpr('xss-stable')"
      }
    }
    description = "Block XSS attacks"
  }

  rule {
    action   = "deny(403)"
    priority = 1001
    match {
      expr {
        expression = "evaluatePreconfiguredExpr('sqli-stable')"
      }
    }
    description = "Block SQL injection"
  }

  rule {
    action   = "allow"
    priority = 2147483647
    match {
      versioned_expr = "SRC_IPS_V1"
      config {
        src_ip_ranges = ["*"]
      }
    }
    description = "Default allow rule"
  }
}

# IAM — Workload Identity binding for platform service account
resource "google_service_account" "platform_sa" {
  account_id   = "sa-kbc-platform-${var.environment}"
  display_name = "KBC Platform Service Account (${var.environment})"
  project      = var.project_id
}

resource "google_project_iam_member" "platform_sa_monitoring" {
  project = var.project_id
  role    = "roles/monitoring.metricWriter"
  member  = "serviceAccount:${google_service_account.platform_sa.email}"
}

resource "google_project_iam_member" "platform_sa_logging" {
  project = var.project_id
  role    = "roles/logging.logWriter"
  member  = "serviceAccount:${google_service_account.platform_sa.email}"
}
