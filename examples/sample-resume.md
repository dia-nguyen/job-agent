**Jane Smith**
Austin, TX | 512-555-0147 | [jane@janesmith.dev](mailto:jane@janesmith.dev) | [Portfolio](https://janesmith.dev) | [LinkedIn](https://linkedin.com/in/janesmith) | [Github](https://github.com/janesmith)

**Technical Skills**
**Languages** — Go, Python, TypeScript, Java, SQL, Rust, Terraform (HCL)
**Infrastructure** — Kubernetes, Docker, AWS (ECS, EKS, RDS, SQS, CloudFormation), GCP (GKE, Cloud Run), Datadog, PagerDuty, Prometheus, Grafana, Consul, Vault
**Data & Messaging** — PostgreSQL, Redis, Kafka, RabbitMQ, Elasticsearch, Apache Airflow, dbt
**Practices** — CI/CD (GitHub Actions, ArgoCD), Infrastructure as Code, Observability, Incident Response, SLO/SLI Design

**Professional Experience**
**Senior Backend Engineer** June 2024 – Current
_Ridgeline Finance — Fintech / Portfolio Management Platform_ Reno, NV (Remote)

- Designed and built a real-time portfolio reconciliation engine in Go processing 2M+ daily transactions across custodian feeds, reducing reconciliation discrepancies by 87% compared to the legacy batch system.
- Migrated authentication layer from a monolithic session store to a distributed JWT + refresh token architecture backed by Redis, enabling horizontal scaling across 3 regions with zero-downtime deployments.
- Built Kafka-based event pipeline for trade settlement notifications, decoupling downstream consumers and reducing P99 settlement latency from 12s to 800ms.
- Led incident response for a critical database failover event affecting 400+ institutional clients; authored post-mortem and implemented automated runbooks that reduced MTTR from 45min to under 8min.

**Backend Engineer** August 2021 – May 2024
_Greenfield Logistics — Supply Chain SaaS_ Austin, TX

- Owned the shipment tracking microservice (Go + gRPC), handling 50K+ concurrent WebSocket connections for real-time GPS updates across a fleet of 8,000 vehicles.
- Architected a warehouse inventory sync pipeline using **Apache Airflow** and **dbt**, consolidating data from 6 third-party WMS providers into a unified analytics layer powering the operations dashboard.
- Reduced infrastructure costs by 35% by profiling and right-sizing ECS task definitions, implementing spot instance strategies, and consolidating underutilized RDS instances.
- Mentored 2 junior engineers through code reviews and weekly architecture deep-dives; both promoted within 12 months.

**Software Engineer** January 2019 – July 2021
_Weatherbee Labs — IoT / Climate Analytics Startup_ Boulder, CO

- Built ingestion pipeline processing 500K+ sensor readings/minute from distributed IoT weather stations using Python, Kafka, and TimescaleDB.
- Developed anomaly detection service using statistical models (z-score, DBSCAN) to flag faulty sensors, reducing false-positive alerts by 60%.
- Created internal CLI tooling in Python for managing fleet firmware deployments across 12,000+ edge devices.

**Education**
**University of Texas at Austin** — B.S. Computer Science May 2018
**AWS Solutions Architect – Associate** — Certified March 2022
