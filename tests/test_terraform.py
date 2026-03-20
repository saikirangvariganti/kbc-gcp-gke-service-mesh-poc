"""Tests for GCP Terraform configuration."""
import pytest
import os

INFRA_DIR = os.path.join(os.path.dirname(__file__), "..", "infra")


def read_tf(filename):
    with open(os.path.join(INFRA_DIR, filename)) as f:
        return f.read()


class TestTerraformMain:

    def test_main_tf_exists(self):
        assert os.path.isfile(os.path.join(INFRA_DIR, "main.tf"))

    def test_terraform_required_version(self):
        assert "required_version" in read_tf("main.tf")

    def test_google_provider_configured(self):
        assert "hashicorp/google" in read_tf("main.tf")

    def test_gcs_backend_configured(self):
        assert 'backend "gcs"' in read_tf("main.tf")

    def test_gke_cluster_resource_defined(self):
        assert "google_container_cluster" in read_tf("main.tf")

    def test_gke_node_pool_defined(self):
        assert "google_container_node_pool" in read_tf("main.tf")

    def test_vpc_network_defined(self):
        assert "google_compute_network" in read_tf("main.tf")

    def test_subnet_defined(self):
        assert "google_compute_subnetwork" in read_tf("main.tf")

    def test_cloud_armor_waf_defined(self):
        assert "google_compute_security_policy" in read_tf("main.tf")

    def test_waf_xss_rule_present(self):
        assert "xss-stable" in read_tf("main.tf")

    def test_waf_sqli_rule_present(self):
        assert "sqli-stable" in read_tf("main.tf")

    def test_workload_identity_configured(self):
        assert "workload_identity_config" in read_tf("main.tf")

    def test_private_cluster_enabled(self):
        assert "enable_private_nodes" in read_tf("main.tf")

    def test_iam_service_account_defined(self):
        assert "google_service_account" in read_tf("main.tf")

    def test_iam_monitoring_role_assigned(self):
        assert "roles/monitoring.metricWriter" in read_tf("main.tf")

    def test_shielded_instance_config(self):
        assert "shielded_instance_config" in read_tf("main.tf")

    def test_autoscaling_configured(self):
        assert "autoscaling" in read_tf("main.tf")


class TestTerraformVariables:

    def test_variables_tf_exists(self):
        assert os.path.isfile(os.path.join(INFRA_DIR, "variables.tf"))

    def test_project_id_variable(self):
        assert 'variable "project_id"' in read_tf("variables.tf")

    def test_region_variable(self):
        assert 'variable "region"' in read_tf("variables.tf")

    def test_environment_variable_with_validation(self):
        content = read_tf("variables.tf")
        assert 'variable "environment"' in content
        assert "validation" in content


class TestTerraformOutputs:

    def test_outputs_tf_exists(self):
        assert os.path.isfile(os.path.join(INFRA_DIR, "outputs.tf"))

    def test_cluster_name_output(self):
        assert "cluster_name" in read_tf("outputs.tf")

    def test_waf_policy_output(self):
        assert "waf_policy" in read_tf("outputs.tf")

    def test_workload_identity_output(self):
        assert "workload_identity" in read_tf("outputs.tf")
