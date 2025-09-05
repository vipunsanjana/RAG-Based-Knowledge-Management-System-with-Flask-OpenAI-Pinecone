
# 📚 RAG-Based Knowledge Management System (KMS)

This repository demonstrates an **end-to-end Retrieval-Augmented Generation (RAG) Knowledge Management System**, leveraging **OpenAI for generative AI**, **Pinecone as a vector database**, and deployed using **Docker** on **AWS ECS/ECR**. The deployment is automated via **GitHub Actions** with a **self-hosted runner**.

The system consists of:

* **Backend (FastAPI)**: Handles queries, AI processing, and API endpoints
* **Frontend (React)**: Web interface for users to interact with the KMS

---

## 🔑 Features

* **RAG-Powered Knowledge Retrieval**: Semantic search with embeddings using OpenAI & Pinecone
* **FastAPI Backend**: REST API for query handling
* **React Frontend**: Modern web interface
* **Dockerized Deployment**: Consistent environment for dev and prod
* **AWS ECS & ECR**: Scalable deployment with container hosting
* **CI/CD Automation**: GitHub Actions workflow with self-hosted runner
* **CloudWatch Logging**: Monitor ECS task logs
* **Environment Management**: Configurable via GitHub Secrets or `.env` file

---

## 🏗 Architecture

```
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI Backend (app/)
 │
 ▼
OpenAI API ↔ Pinecone Vector DB
 │
 ▼
Docker Containers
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
* Node.js 18+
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

| Secret Name               | Description                  |
| ------------------------- | ---------------------------- |
| `AWS_ACCESS_KEY_ID`       | AWS IAM Access Key           |
| `AWS_SECRET_ACCESS_KEY`   | AWS IAM Secret Key           |
| `AWS_REGION`              | AWS Region (e.g., us-east-1) |
| `AWS_ACCOUNT_ID`          | AWS Account ID               |
| `ECR_REPOSITORY_BACKEND`  | Name of Backend ECR Repo     |
| `ECR_REPOSITORY_FRONTEND` | Name of Frontend ECR Repo    |
| `ECS_CLUSTER`             | ECS Cluster Name             |
| `ECS_SERVICE_BACKEND`     | ECS Backend Service Name     |
| `ECS_SERVICE_FRONTEND`    | ECS Frontend Service Name    |
| `OPENAI_API_KEY`          | OpenAI API Key               |
| `PINECONE_API_KEY`        | Pinecone API Key             |
| `PINECONE_ENV`            | Pinecone Environment         |
| `VITE_API_URL`                | Backend API URL for frontend |

---

## 🛠 Local Setup

### Backend (FastAPI)

1. Clone the repository:

```bash
git clone https://github.com/vipunsanjana/RAG-Based-Knowledge-Management-System-LLMs-with-Flask-OpenAI-Pinecone.git
cd RAG-Based-Knowledge-Management-System-LLMs-with-Flask-OpenAI-Pinecone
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

4. Run backend locally:

```bash
uvicorn app.main:app --reload
```

Access at `http://localhost:8000`.

### Frontend (React)

1. Navigate to frontend folder:

```bash
cd client
```

2. Install dependencies:

```bash
npm install
```

3. Create `.env` file:

```env
VITE_API_URL=http://localhost:8000
```

4. Run frontend locally:

```bash
npm run dev
```

Access at `http://localhost:5173`.

---

## 📦 Docker

### Backend Docker

```bash
docker build -t rag-kms-backend .
docker run -p 8000:8000 rag-kms-backend
```

### Frontend Docker

```bash
docker build -t rag-kms-frontend ./frontend
docker run -p 3000:3000 rag-kms-frontend
```

---

## 🚀 Deployment via GitHub Actions

The workflow (`.github/workflows/ci-cd.yml`) automates:

1. Checkout repository
2. Configure AWS CLI
3. Login to ECR
4. Build & tag Docker images for backend & frontend
5. Push images to ECR
6. Update ECS services with new images
7. Fetch ECS task logs via CloudWatch

---

## 🌐 OpenAI & Pinecone Integration

* **OpenAI**: Handles query processing, embeddings, and AI-generated responses
* **Pinecone**: Stores vector embeddings for fast semantic search

This allows the system to **retrieve relevant knowledge** and generate **context-aware responses**.

---

## 📂 File Structure

```
├─ RAG/                   # Backend
│   ├─ requirements.txt   # Python dependencies
│   ├─ Dockerfile         # Backend Docker
│   └─ app/          
│       ├─ main.py        # FastAPI entrypoint 
│       └─ data/          # Optional data folder
│
├─ frontend/              # React frontend
│   ├─ Dockerfile         # Frontend Docker
│   ├─ src/
│   ├─ public/
│   ├─ package.json
│   └─ vite.config.js
│
├─ .github/workflows/     # CI/CD workflows
│   └─ ci-cd.yml
│
└─ README.md              # Project documentation

```

---

## 📌 Notes

* Ensure **self-hosted runner** has Docker & AWS CLI installed
* ECS services must allow **force-new-deployment** for automatic updates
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
