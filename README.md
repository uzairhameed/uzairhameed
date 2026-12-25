# Uzair Hameed

**DevOps Engineer | AWS | Docker & Kubernetes | Jenkins & GitHub Actions | GitOps (Argo CD) | Terraform | AI/LLM & RAG | Python | FastAPI | Open-Source Contributor**

I ship and operate containerized workloads across **Kubernetes** and **AWS**, automate delivery with **CI/CD** and **GitOps**, and keep production data stores and observability stacks reliable. Outside core infrastructure, I build LLM-powered backend services and contribute to cloud-native open source.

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
| [podman-desktop/extension-kubernetes-dashboard](https://github.com/podman-desktop/extension-kubernetes-dashboard) | [#1693 fix: check apiVersion when identifying Kubernetes Status responses](https://github.com/podman-desktop/extension-kubernetes-dashboard/pull/1693) | Open | 2026-12-25 |
| [open-telemetry/opentelemetry-lambda](https://github.com/open-telemetry/opentelemetry-lambda) | [#3057 feat(collector): support faas.invocation.id in coldstartprocessor](https://github.com/open-telemetry/opentelemetry-lambda/pull/3057) | Merged | 2026-12-25 |
| [open-telemetry/opentelemetry-lambda](https://github.com/open-telemetry/opentelemetry-lambda) | [#3061 ci: determine distro working directories from changed files](https://github.com/open-telemetry/opentelemetry-lambda/pull/3061) | Merged | 2026-12-24 |
<!--RECENT_PRS_END-->
 
**[See all merged / open PRs →](https://github.com/uzairhameed/uzairhameed/blob/main/CONTRIBUTIONS.md)**

## Projects

### Multimodal RAG Chatbot (StudyMate - 3 tier application)
**Tech Steck**: Python, FastAPI, Streamlit, Docker, AWS EC2, S3, Nginx, PostgreSQL, Qdrant | [Repository](https://github.com/uzairhameed/multimodal-rag-chatbot)

Developed and deployed a multimodal Retrieval-Augmented Generation (RAG) application that allows users to upload learning materials, organize them into private study rooms, and ask questions answered using their own content with source citations.

- **Deployment & Containerization**: Containerized 4 services (frontend, backend, PostgreSQL, Qdrant) with Docker Compose; deployed on AWS EC2 behind Nginx reverse proxy with WebSocket support
- **Backend & Storage**: Built FastAPI backend with JWT authentication, role-based room access (owners, members) and chat history in PostgreSQL (SQLAlchemy, Alembic); stored original files in AWS S3 with processing-status tracking.
- **RAG Pipeline**: Developed ingestion pipeline for 9 file formats, including PDF, DOCX, audio and video; generated SentenceTransformers embeddings stored in Qdrant, with Groq vision and Whisper transcription; answers cite sources

### FastAPI Task Management API

**Tech Steck**: Python, FastAPI, PostgreSQL, SQLAlchemy, Docker, Jenkins, AWS EC2, ECS, ECR, Fargate, CloudWatch | [Repository](https://github.com/uzairhameed/fastapi-task-management-api)

Developed a secure Task Management REST API with JWT-based authentication, user-specific task management, PostgreSQL integration, and automated testing. Containerized the application and implemented CI/CD workflows with Jenkins, alongside AWS container deployments.

- **Backend Development & Security**: Developed REST APIs using FastAPI, SQLAlchemy, and PostgreSQL, implementing JWT authentication, secure password hashing, user-specific task ownership, CRUD operations, and Alembic database migrations.
- **Containerization & CI/CD Automation**: Containerized the application using a multi-stage Dockerfile and automated GitHub webhook-triggered builds, versioned Docker image publishing, and EC2 deployment using Jenkins, Docker Hub, and Docker Compose. Implemented reusable pipeline logic through a Jenkins Shared Library.
- **AWS Container Deployment**: Deployed containerized workloads using Amazon ECS and AWS Fargate, published images to Amazon ECR, configured IAM roles and security groups, and integrated CloudWatch for container logging and monitoring.


