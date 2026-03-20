"""Tests for Istio service mesh configuration files."""
import pytest
import os
import yaml

ISTIO_DIR = os.path.join(os.path.dirname(__file__), "..", "k8s", "istio")


def load_all(filename):
    with open(os.path.join(ISTIO_DIR, filename)) as f:
        return [d for d in yaml.safe_load_all(f) if d]


class TestMeshConfig:

    def test_mesh_config_file_exists(self):
        assert os.path.isfile(os.path.join(ISTIO_DIR, "mesh_config.yaml"))

    def test_mesh_config_is_configmap(self):
        docs = load_all("mesh_config.yaml")
        kinds = [d.get("kind") for d in docs]
        assert "ConfigMap" in kinds

    def test_mesh_config_in_istio_system_namespace(self):
        docs = load_all("mesh_config.yaml")
        configmap = next(d for d in docs if d.get("kind") == "ConfigMap")
        assert configmap["metadata"]["namespace"] == "istio-system"

    def test_mesh_config_has_mesh_key(self):
        docs = load_all("mesh_config.yaml")
        configmap = next(d for d in docs if d.get("kind") == "ConfigMap")
        assert "mesh" in configmap.get("data", {})


class TestPeerAuthentication:

    def test_peer_auth_file_exists(self):
        assert os.path.isfile(os.path.join(ISTIO_DIR, "peer_authentication.yaml"))

    def test_peer_authentication_resource_present(self):
        with open(os.path.join(ISTIO_DIR, "peer_authentication.yaml")) as f:
            content = f.read()
        assert "PeerAuthentication" in content

    def test_strict_mtls_mode(self):
        with open(os.path.join(ISTIO_DIR, "peer_authentication.yaml")) as f:
            content = f.read()
        assert "STRICT" in content

    def test_authorization_policy_deny_all(self):
        with open(os.path.join(ISTIO_DIR, "peer_authentication.yaml")) as f:
            content = f.read()
        assert "AuthorizationPolicy" in content

    def test_request_authentication_jwt(self):
        with open(os.path.join(ISTIO_DIR, "peer_authentication.yaml")) as f:
            content = f.read()
        assert "RequestAuthentication" in content

    def test_jwt_uses_google_iap(self):
        with open(os.path.join(ISTIO_DIR, "peer_authentication.yaml")) as f:
            content = f.read()
        assert "cloud.google.com/iap" in content


class TestVirtualService:

    def test_virtual_service_file_exists(self):
        assert os.path.isfile(os.path.join(ISTIO_DIR, "virtual_service.yaml"))

    def test_virtual_service_resource_present(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "VirtualService" in content

    def test_gateway_resource_present(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "Gateway" in content

    def test_canary_routing_defined(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "canary" in content

    def test_timeout_configured(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "timeout" in content

    def test_retry_policy_defined(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "retries" in content

    def test_https_redirect_configured(self):
        with open(os.path.join(ISTIO_DIR, "virtual_service.yaml")) as f:
            content = f.read()
        assert "httpsRedirect" in content


class TestDestinationRule:

    def test_destination_rule_file_exists(self):
        assert os.path.isfile(os.path.join(ISTIO_DIR, "destination_rule.yaml"))

    def test_destination_rule_resource_present(self):
        with open(os.path.join(ISTIO_DIR, "destination_rule.yaml")) as f:
            content = f.read()
        assert "DestinationRule" in content

    def test_circuit_breaker_outlier_detection(self):
        with open(os.path.join(ISTIO_DIR, "destination_rule.yaml")) as f:
            content = f.read()
        assert "outlierDetection" in content

    def test_istio_mutual_tls(self):
        with open(os.path.join(ISTIO_DIR, "destination_rule.yaml")) as f:
            content = f.read()
        assert "ISTIO_MUTUAL" in content

    def test_stable_and_canary_subsets_defined(self):
        with open(os.path.join(ISTIO_DIR, "destination_rule.yaml")) as f:
            content = f.read()
        assert "stable" in content
        assert "canary" in content

    def test_connection_pool_configured(self):
        with open(os.path.join(ISTIO_DIR, "destination_rule.yaml")) as f:
            content = f.read()
        assert "connectionPool" in content
