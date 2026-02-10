# AI Digital Twin Framework

A gold-standard, enterprise-grade open-source framework for building multimodal AI Digital Twins. Designed for scalability, low-latency voice interactions, and robust governance.

## 🚀 Key Features

- **Scalable Multi-Agent Orchestration**: Built with LangGraph for complex, stateful multi-agent workflows.
- **Provider-Agnostic**: Seamlessly switch between OpenAI, Gemini, and local LLMs.
- **Voice-First Design**: Dedicated voice pipelines with linear, linear-and-ephemeral response formatting.
- **Local NLU Fast-Path**: ultra-low latency intent detection for common voice commands (cancel, confirm) without LLM calls.
- **Enterprise Governance**: Built-in audit logging with automatic PII redaction and policy-based tool permissions.
- **Dockerized Roll-up**: Ready for production deployment with Ubuntu-style containerization.

## 🏗️ Architecture

```mermaid
graph TD
    A[Voice/Chat Input] --> B{Local NLU}
    B -- Confidence > 0.85 --> C[Local Fast-Path]
    B -- Confidence < 0.85 --> D[Agent Orchestrator (LangGraph)]
    D --> E[Model Provider (OpenAI/Gemini)]
    D --> F[Knowledge Service (RAG)]
    C & D --> G[Voice Safe Formatter]
    G --> H[Output]
    H --> I[Audit Logger + PII Masking]
```

## 🛠️ Quick Start

### Prerequisites
- Python 3.11+
- Poetry
- Docker & Docker Compose

### Installation
```bash
pip install ai-digital-twin
```
*Or clone and install from source:*
```bash
git clone https://github.com/prodigal-son/ai-digital-twin.git
cd ai-digital-twin
poetry install
```

### Running with Docker
```bash
docker-compose up -d --build
```

## 📄 Configuration

Each agent is defined declaratively in YAML located in `config/agents/`.

```yaml
name: "supervisor"
persona: "You are a professional AI persona..."
tools: ["search", "calendar"]
policies: ["standard-safety"]
```

## 🤝 Contributing

We welcome contributions! Please see our [CONTRIBUTING.md](CONTRIBUTING.md) (coming soon) for guidelines.

## ⚖️ License

Distributed under the Apache-2.0 License.
