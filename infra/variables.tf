variable "project_id" {
  type        = string
  description = "GCP project ID"
  default     = "kbc-platform-sheffield-prod"
}

variable "region" {
  type        = string
  description = "GCP region"
  default     = "europe-west2"
}

variable "environment" {
  type        = string
  description = "Deployment environment"
  default     = "production"
  validation {
    condition     = contains(["dev", "staging", "production"], var.environment)
    error_message = "Must be dev, staging, or production."
  }
}

variable "node_count" {
  type        = number
  description = "Initial node count per zone"
  default     = 3
}

variable "node_machine_type" {
  type        = string
  description = "GKE node machine type"
  default     = "e2-standard-4"
}
