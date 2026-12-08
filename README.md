# Uzair Hameed

*DevOps Engineer | Kubernetes, AWS, CI/CD | LLM & RAG | Open-Source Contributor*

I ship and operate containerized workloads across **Kubernetes** and **AWS (ECS / Fargate)**, automate delivery with **CI/CD** and **GitOps**, and keep production data stores and observability stacks reliable. Outside core infrastructure, I build LLM-powered backend services and contribute to cloud-native open source.

[LinkedIn](https://www.linkedin.com/in/uzairhameed/) · [X](https://x.com/uzairhameed00) · [Email](mailto:uzairhameed98@gmail.com)

---

## Tech stack

| | |
|---|---|
| **Cloud** | AWS (EC2, ECS, Fargate, ECR, S3, RDS, Lambda, IAM, CloudWatch) |
| **Containers & Orchestration** | Docker, Kubernetes |
| **CI/CD & GitOps** | Jenkins, GitHub Actions, GitOps (Argo CD) |
| **Infrastructure as Code** | Terraform |
| **Monitoring & Logging** | Prometheus, Grafana |
| **Networking** | TCP/IP, DNS, HTTP/HTTPS, Nginx |
| **Languages & Scripting** | Python, Go, Bash, JavaScript, PHP |
| **Frameworks** | FastAPI, Vue.js, Laravel |
| **AI / RAG** | LLM integration, prompt engineering, embeddings, semantic search, Qdrant, ChromaDB |
| **Databases** | PostgreSQL, MySQL, MongoDB |
| **Systems & Tools** | Linux Administration, Git, Pytest |

---

## Stats
 
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairhameed/uzairhameed/main/assets/stats-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairhameed/uzairhameed/main/assets/stats-light.svg">
    <img alt="GitHub activity stats" src="https://raw.githubusercontent.com/uzairhameed/uzairhameed/main/assets/stats-dark.svg" width="100%">
  </picture>
</p>
<sub>Generated from the GitHub API and refreshed daily.</sub>
 
---
 
## Open source contributions
 
<!--RECENT_PRS_START-->
| Project | Pull request | Status | Date |
|---|---|---|---|
| [open-telemetry/opentelemetry-ruby-contrib](https://github.com/open-telemetry/opentelemetry-ruby-contrib) | [#2767 test(httpx): read Traceparent from WebMock request signature](https://github.com/open-telemetry/opentelemetry-ruby-contrib/pull/2767) | Open | 2026-12-08 |
| [open-telemetry/opentelemetry-dotnet-contrib](https://github.com/open-telemetry/opentelemetry-dotnet-contrib) | [#6141 [Resources.AWS] Fall back to ECS metadata DockerId for container.id](https://github.com/open-telemetry/opentelemetry-dotnet-contrib/pull/6141) | Open | 2026-11-27 |
| [metal3-io/metal3-io.github.io](https://github.com/metal3-io/metal3-io.github.io) | [#656 Update black pre-commit hook to fix CI on Python 3.14](https://github.com/metal3-io/metal3-io.github.io/pull/656) | Merged | 2026-11-05 |
<!--RECENT_PRS_END-->
 
**[See all merged / open PRs →](https://github.com/uzairhameed/uzairhameed/blob/main/CONTRIBUTIONS.md)**

## Projects

### [StudyMate: multimodal RAG study assistant](https://github.com/uzairhameed/multimodal-rag-chatbot)

Students upload notes, slides, PDFs, audio and video to shared study rooms, then ask questions and get answers with source references.

- Ingests PDF, DOCX, PPTX, CSV, text, images, audio and video, with chunking, embeddings, reranking and room-scoped vector search
- FastAPI backend with JWT auth, PostgreSQL and Alembic migrations, Qdrant for vectors, S3 for file storage, Streamlit UI
- Deployed with Docker Compose on AWS EC2 behind Nginx

**Currently:** contributing to OpenTelemetry and Meshery.
