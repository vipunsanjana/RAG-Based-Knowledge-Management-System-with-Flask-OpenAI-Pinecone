
# 📚 RAG-Based Knowledge Management System (KMS)

This repository demonstrates an **end-to-end Retrieval-Augmented Generation (RAG) Knowledge Management System**, leveraging **OpenAI for generative AI**, **Pinecone as a vector database**, and deployed using **Docker** on **AWS ECS/ECR**. The deployment is automated via **GitHub Actions** with a **self-hosted runner**.

---

## 🔑 Features

* **RAG-Powered Knowledge Retrieval**: Semantic search with embeddings using OpenAI & Pinecone
* **Flask REST API**: Backend for handling queries and AI responses
* **Dockerized Deployment**: Consistent runtime environment for development and production
* **AWS ECS & ECR**: Scalable deployment with Docker container hosting
* **CI/CD Automation**: GitHub Actions workflow with self-hosted runner
* **CloudWatch Logging**: Monitor ECS task logs easily
* **Environment Management**: Configurable via GitHub Secrets or `.env` file

---

## 🏗 Architecture

```
User Queries
     │
     ▼
Flask API (app/)
     │
     ▼
OpenAI API ↔ Pinecone Vector DB
     │
     ▼
Docker Container
     │
     ▼
AWS ECS Service (Auto Scaling)
     │
     ▼
CloudWatch Logs
```

---

## ⚙️ Prerequisites

* Python 3.9+
* Docker installed locally
* AWS account with:

  * ECS Cluster & Service
  * ECR Repository
  * IAM user with ECS/ECR/CloudWatch access
* GitHub repository with self-hosted runner
* OpenAI API Key
* Pinecone API Key & Environment

---

## 📝 GitHub Secrets

| Secret Name             | Description                  |
| ----------------------- | ---------------------------- |
| `AWS_ACCESS_KEY_ID`     | AWS IAM Access Key           |
| `AWS_SECRET_ACCESS_KEY` | AWS IAM Secret Key           |
| `AWS_REGION`            | AWS Region (e.g., us-east-1) |
| `AWS_ACCOUNT_ID`        | AWS Account ID               |
| `ECR_REPOSITORY`        | Name of ECR Repository       |
| `ECS_CLUSTER`           | ECS Cluster Name             |
| `ECS_SERVICE`           | ECS Service Name             |
| `OPENAI_API_KEY`        | OpenAI API Key               |
| `PINECONE_API_KEY`      | Pinecone API Key             |
| `PINECONE_ENV`          | Pinecone Environment         |
| `AWS_BUCKET_NAME`       | Optional S3 Bucket Name      |

---

## 🛠 Local Setup

1. Clone the repository:

```bash
git clone https://github.com/vipunsanjana/rag-kms.git
cd rag-kms
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Create `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENV=your_pinecone_env
AWS_ACCESS_KEY=your_aws_access_key
AWS_SECRET_KEY=your_aws_secret
AWS_BUCKET_NAME=optional_bucket_name
```

4. Run locally:

```bash
uvicorn app.main:app --reload
```

Access at `http://localhost:8000`.

---

## 📦 Docker

Build Docker image:

```bash
docker build -t rag-kms .
```

Run locally:

```bash
docker run -p 8000:8000 rag-kms
```

---

## 🚀 Deployment via GitHub Actions

The workflow (`.github/workflows/ci-cd.yml`) automates:

1. Checkout repository
2. Configure AWS CLI
3. Login to ECR
4. Build & tag Docker image
5. Push Docker image to ECR
6. Update ECS service with new image
7. Fetch ECS task logs via CloudWatch

Logs are echoed for debugging.

---

## 🌐 OpenAI & Pinecone Integration

* **OpenAI**: Handles query processing, embeddings, and AI-generated responses
* **Pinecone**: Stores vector embeddings, enabling fast semantic search

This allows the system to **retrieve relevant knowledge** and generate **context-aware responses**.

---

## 📂 File Structure

```
├─ app/
│   ├─ main.py           # FastAPI entrypoint
│   ├─ config.py         # Configuration & env loading
│   ├─ models            # Models
│   └─ services          # Services
├─ requirements.txt      # Python dependencies
├─ Dockerfile            # Docker configuration
├─ .github/workflows/    # CI/CD workflows
│   └─ ci-cd.yml
├─ README.md             # Project documentation
└─ .env                  # Environment variables (not committed)
```

---

## 📌 Notes

* Ensure **self-hosted runner** has Docker & AWS CLI installed
* ECS service must allow **force-new-deployment** for automatic updates
* Monitor logs via **CloudWatch**

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Open a pull request

---

## 👨‍💻 Author

**Vipun Sanjana**

* GitHub: [https://github.com/vipunsanjana](https://github.com/vipunsanjana)
* Portfolio: [https://vipunsanjana.dev](https://vipunsanjana.dev)

---

## 🔗 References

* [AWS ECS Documentation](https://docs.aws.amazon.com/ecs/latest/developerguide/what-is-ecs.html)
* [AWS ECR Documentation](https://docs.aws.amazon.com/ecr/)
* [GitHub Actions](https://docs.github.com/en/actions)
* [Pinecone Docs](https://docs.pinecone.io/)
* [OpenAI API Docs](https://platform.openai.com/docs/)

---
