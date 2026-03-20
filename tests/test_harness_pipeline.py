"""Tests for Harness CD pipeline configuration."""
import pytest
import os
import yaml

HARNESS_DIR = os.path.join(os.path.dirname(__file__), "..", "harness")


class TestHarnessPipeline:

    def _load_pipeline(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            return yaml.safe_load(f)

    def test_pipeline_file_exists(self):
        assert os.path.isfile(os.path.join(HARNESS_DIR, "canary_pipeline.yaml"))

    def test_pipeline_has_name(self):
        pipeline = self._load_pipeline()
        assert "name" in pipeline["pipeline"]

    def test_pipeline_has_stages(self):
        pipeline = self._load_pipeline()
        assert "stages" in pipeline["pipeline"]
        assert len(pipeline["pipeline"]["stages"]) >= 3

    def test_pipeline_has_canary_stage(self):
        pipeline = self._load_pipeline()
        stage_names = [s["stage"]["name"] for s in pipeline["pipeline"]["stages"]]
        assert any("Canary" in name or "canary" in name for name in stage_names)

    def test_pipeline_has_full_rollout_stage(self):
        pipeline = self._load_pipeline()
        stage_names = [s["stage"]["name"] for s in pipeline["pipeline"]["stages"]]
        assert any("Rollout" in name or "rollout" in name for name in stage_names)

    def test_pipeline_has_rollback_steps(self):
        pipeline = self._load_pipeline()
        assert "rollbackSteps" in pipeline["pipeline"]

    def test_pipeline_uses_kubernetes_deployment(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            content = f.read()
        assert "Kubernetes" in content or "K8s" in content

    def test_pipeline_has_dynatrace_verification(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            content = f.read()
        assert "Dynatrace" in content or "dynatrace" in content

    def test_pipeline_has_canary_deploy_step(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            content = f.read()
        assert "K8sCanaryDeploy" in content

    def test_pipeline_has_rollback_on_failure(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            content = f.read()
        assert "StageRollback" in content or "Rollback" in content

    def test_pipeline_references_kbc_project(self):
        pipeline = self._load_pipeline()
        p = pipeline["pipeline"]
        assert "kbc" in p.get("projectIdentifier", "").lower() or "kbc" in p.get("orgIdentifier", "").lower()

    def test_pipeline_has_wait_step_for_bake(self):
        with open(os.path.join(HARNESS_DIR, "canary_pipeline.yaml")) as f:
            content = f.read()
        assert "Wait" in content or "bake" in content.lower()
