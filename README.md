# kbc-gcp-gke-service-mesh-poc

GCP GKE service mesh POC demonstrating skills for the **Cloud Platform Engineer (SRE)** contract role at KBC Technologies (Sheffield).

## What This Demonstrates

- **GCP GKE** cluster provisioned via Terraform with Cloud Armor WAF
- **Istio** service mesh with mTLS, traffic management, and Envoy telemetry
- **Apigee** API Gateway proxy configuration with OAuth and OpenAPI
- **Harness CD** pipeline with canary deployment strategy
- **Dynatrace** SLO/SLI observability instrumentation
- **GitHub Actions** CI pipeline for infrastructure validation

## Stack

| Tool | Purpose |
|------|---------|
| GCP / GKE | Container platform — Google Kubernetes Engine |
| Terraform | IaC — GKE, networking, Cloud Armor, IAM |
| Istio | Service mesh — mTLS, traffic policies, Envoy telemetry |
| Apigee | API Gateway — OAuth, OpenAPI, rate limiting |
| Harness | CD platform — canary deployments, rollback gates |
| Dynatrace | Observability — SLO/SLI, distributed tracing, anomaly detection |
| GitHub Actions | CI pipeline — Terraform validate, policy checks |

## Repository Structure

```
kbc-gcp-gke-service-mesh-poc/
├── infra/
│   ├── main.tf              # GKE cluster, networking, Cloud Armor
│   ├── variables.tf
│   └── outputs.tf
├── k8s/
│   └── istio/
│       ├── mesh_config.yaml         # Istio MeshConfig — mTLS
│       ├── peer_authentication.yaml # mTLS PeerAuthentication
│       ├── virtual_service.yaml     # Traffic management
│       └── destination_rule.yaml    # Circuit breaking + load balancing
├── harness/
│   └── canary_pipeline.yaml        # Harness CD canary deployment
├── tests/
│   ├── test_terraform.py
│   ├── test_istio_config.py
│   └── test_harness_pipeline.py
└── .github/
    └── workflows/
        └── ci.yml
```

## Running Tests

```bash
pip install pytest pyyaml
pytest tests/ -v
```
