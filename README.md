# UrbanMind — Autonomous Smart City Multi-Agent AI Backend

![UrbanMind Banner](https://img.shields.io/badge/UrbanMind-Smart%20City%20AI-blue?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-Qwen%203.8%20%2F%20Llama%203.3-orange?style=for-the-badge)
![NVIDIA NIM](https://img.shields.io/badge/NVIDIA%20NIM-Kimi%20K3-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-IsolationForest-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**UrbanMind** is an autonomous, real-time smart city management and incident response backend powered by a **Multi-Agent Large Language Model (LLM)** hierarchy and **online Machine Learning anomaly detection**.

The system ingests continuous high-frequency telemetry across 5 core civic domains (Traffic, Energy, Public Safety, Environment, Waste Management), delegates micro-decisions to dedicated domain specialist agents, and aggregates city-wide intelligence through a **Master Orchestrator Agent** that cross-correlates cross-domain dynamics and resolves conflicting municipal directives.

---

## 📑 Table of Contents

1. [Key Features](#-key-features)
2. [System Architecture](#-system-architecture)
3. [Specialist Agents Hierarchy](#-specialist-agents-hierarchy)
4. [Tech Stack](#-tech-stack)
5. [Prerequisites & Requirements](#-prerequisites--requirements)
6. [Quickstart & Installation](#-quickstart--installation)
7. [Configuration (.env)](#-configuration-env)
8. [Comprehensive API Reference](#-comprehensive-api-reference)
9. [Real-time WebSockets](#-real-time-websockets)
10. [Machine Learning Anomaly Detection](#-machine-learning-anomaly-detection)
11. [Testing & Verification Guide](#-testing--verification-guide)
12. [Project Structure](#-project-structure)
13. [Troubleshooting & FAQs](#-troubleshooting--faqs)
14. [Hackathon Demo Walkthrough](#-hackathon-demo-walkthrough)
15. [License](#-license)

---

## 🌟 Key Features

- 🤖 **Autonomous Multi-Agent Swarm**: 5 autonomous specialist agents that continuously reason over live IoT telemetry using state-of-the-art LLMs.
- 🧠 **Master Orchestrator Cross-Reasoning**: Detects inter-domain correlations (e.g., high traffic density + high AQI = emission surge) and resolves command conflicts (e.g., traffic rerouting vs. emergency zone closure).
- ⚡ **Dual Provider LLM Engine**: Native support for **Groq** (`qwen/qwen3.8-27b`, `openai/gpt-oss-120b`) for sub-second responses and **NVIDIA NIM** (`moonshotai/kimi-k3`) for deep chain-of-thought reasoning.
- 📈 **Online ML Anomaly Detection**: Unsupervised `IsolationForest` models continuously scoring sensor streams in parallel with LLM evaluation.
- 📡 **Real-time Async Event Bus**: Decoupled in-memory pub/sub pipeline capable of scaling to Redis/Kafka brokers.
- 💬 **Context-Aware City Chat**: Direct conversational assistant that automatically injects a real-time snapshot of the entire city's state into the LLM context.
- 🔌 **Full WebSocket Feed**: Live streaming of sensor updates, agent decisions, and orchestrator commands to power frontend dashboards.

---

## 🏛 System Architecture

```
                                  ┌───────────────────────────────┐
                                  │         IoT Telemetry         │
                                  │ (Traffic, Energy, Safety,...) │
                                  └───────────────┬───────────────┘
                                                  │
                                                  ▼
                                  ┌───────────────────────────────┐
                                  │    Async In-Memory EventBus   │
                                  └───────┬───────────────┬───────┘
                                          │               │
                 ┌────────────────────────┼───────────────┴────────────────────────┐
                 │                        │                                        │
                 ▼                        ▼                                        ▼
    ┌─────────────────────────┐ ┌───────────────────┐                  ┌──────────────────────┐
    │  TrafficSpecialistAgent │ │ EnergySpecialist  │  ... (5 Agents)  │ Online ML Layer      │
    │  (Groq / NVIDIA LLM)    │ │ (Groq / NVIDIA)   │                  │ (IsolationForest)    │
    └────────────┬────────────┘ └─────────┬─────────┘                  └──────────┬───────────┘
                 │                        │                                       │
                 ▼                        ▼                                       ▼
    ┌────────────────────────────────────────────────────────┐         ┌──────────────────────┐
    │              Domain Decisions & Actions                │         │ Anomaly Scores & Flag│
    └────────────────────────────┬───────────────────────────┘         └──────────┬───────────┘
                                 │                                                │
                                 ▼                                                │
    ┌────────────────────────────────────────────────────────┐                    │
    │           Master Orchestrator AI Agent                 │                    │
    │  - Conflict Resolution                                 │                    │
    │  - Cross-Domain Correlation                            │                    │
    │  - Unified City Directives                             │                    │
    └────────────────────────────┬───────────────────────────┘                    │
                                 │                                                │
                                 ▼                                                │
        ┌───────────────────────────────────────────────────┐                     │
        │     FastAPI REST API & WebSocket Streaming Hub    │◄────────────────────┘
        │      (/chat, /sensors, /orchestrator, /ws/*)      │
        └───────────────────────────────────────────────────┘
```

---

## 🤖 Specialist Agents Hierarchy

| Agent | Subscribed Stream | Decision Published | Primary Directives |
| :--- | :--- | :--- | :--- |
| **TrafficAgent** | `sensor.traffic` | `decision.traffic` | Signal timing adjustments, dynamic detour routing, incident clearing. |
| **EnergyAgent** | `sensor.energy` | `decision.energy` | Peak shaving, renewable energy grid balancing, localized load shedding. |
| **SafetyAgent** | `sensor.safety` | `decision.safety` | Crowd crush mitigation, CCTV anomaly verification, patrol dispatch. |
| **EnvironmentAgent** | `sensor.environment` | `decision.environment` | AQI alert broadcasts, acoustic mitigation, heat island warnings. |
| **WasteAgent** | `sensor.waste` | `decision.waste` | Dynamic bin pickup routing, overflow prevention, fleet dispatch. |
| **OrchestratorAgent** | *All decisions* | `orchestrator.command` | Cross-domain arbitration, city status level determination (`normal` / `elevated` / `critical`). |

---

## 💻 Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) (ASGI Async Engine)
- **Language**: Python 3.10+ / 3.11+
- **LLM Providers**:
  - [Groq Cloud](https://console.groq.com/) — Ultra-fast inference with `qwen/qwen3.8-27b`
  - [NVIDIA NIM](https://build.nvidia.com/) — Deep reasoning with `moonshotai/kimi-k3`
- **Machine Learning**: `scikit-learn` (IsolationForest), `numpy`
- **Validation & Serialization**: `Pydantic v2`, `pydantic-settings`
- **HTTP & Streaming**: `httpx` (async SSE streaming), `websockets`

---

## 📋 Prerequisites & Requirements

- Python 3.10, 3.11, or 3.12
- Active internet connection (for cloud LLM inference)
- At least one API key:
  - **Groq API Key** (Free, instant): [https://console.groq.com/keys](https://console.groq.com/keys)
  - **NVIDIA NIM API Key** (Free credits): [https://build.nvidia.com](https://build.nvidia.com)

---

## 🚀 Quickstart & Installation

### Step 1: Clone or Navigate to Project

```bash
cd urbanmind
```

### Step 2: Create & Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create `.env` from `.env.example`:

```powershell
# Windows
Copy-Item .env.example .env

# Linux / macOS
cp .env.example .env
```

Edit `.env` with your API keys:
```ini
GROQ_API_KEY=gsk_your_groq_key_here
PROVIDER=groq
ORCHESTRATOR_INTERVAL=60
SENSOR_INTERVAL=5
```

### Step 5: Start the Server

```bash
python main.py
```

The server will boot on **http://localhost:8001** (or custom `PORT`).
Interactive documentation will be available at **http://localhost:8001/docs**.

---

## ⚙️ Configuration (.env)

| Variable | Default Value | Description |
| :--- | :--- | :--- |
| `PROVIDER` | `groq` | Active LLM provider (`groq` or `nvidia`). |
| `GROQ_API_KEY` | `""` | API key from Groq Console. |
| `GROQ_MODEL` | `qwen/qwen3.8-27b` | Model name for Groq inference. |
| `NVIDIA_API_KEY` | `""` | API key from NVIDIA Build portal. |
| `NVIDIA_MODEL` | `moonshotai/kimi-k3` | Model name for NVIDIA NIM inference. |
| `ORCHESTRATOR_INTERVAL`| `60` | Interval (seconds) between master orchestrator cross-reasoning runs. |
| `SENSOR_INTERVAL` | `5` | Interval (seconds) between simulated IoT sensor data emissions. |
| `PORT` | `8001` | Local port for FastAPI backend. |

---

## 📚 Comprehensive API Reference

### 1. System Health Check
`GET /health`
Returns the status of the server, active LLM provider, and active model.

**Response:**
```json
{
  "status": "ok",
  "provider": "groq",
  "model": "qwen/qwen3.8-27b",
  "project": "UrbanMind"
}
```

---

### 2. Live Sensor Telemetry
`GET /sensors/latest`
Returns the most recent readings from all 5 IoT sensor streams.

**Response:**
```json
{
  "sensor.traffic": {
    "timestamp": 1788164439.17,
    "zone": "zone_C",
    "vehicle_density": 0.42,
    "avg_speed_kmh": 56.0,
    "incident": false
  },
  "sensor.energy": {
    "timestamp": 1788164439.17,
    "grid_load_pct": 44.0,
    "voltage_v": 240.0,
    "kwh_consumed": 714.9,
    "renewable_pct": 52.6
  },
  "sensor.safety": {
    "timestamp": 1788164439.17,
    "location": "highway",
    "crowd_density": 0.22,
    "anomaly_detected": false,
    "camera_id": "cam_20"
  },
  "sensor.environment": {
    "timestamp": 1788164439.17,
    "aqi": 21.8,
    "noise_db": 78.0,
    "temp_c": 34.2,
    "humidity_pct": 75.7
  },
  "sensor.waste": {
    "timestamp": 1788164439.17,
    "bin_id": "bin_079",
    "fill_pct": 95.6,
    "last_collected_hrs": 57.4
  }
}
```

---

### 3. Domain Sensor History
`GET /sensors/{domain}/history?n=20`
Fetches the last `n` historical records for a specific domain (`traffic`, `energy`, `safety`, `environment`, `waste`).

---

### 4. Specialist Agent Decisions
`GET /decisions/latest`
Returns the most recent autonomous structured action plan generated by each specialist agent.

**Response:**
```json
{
  "traffic": [{
    "severity": "low",
    "action": "Maintain current signal timing and monitor traffic flow.",
    "signal_timing": "normal",
    "reroute_suggested": false,
    "reason": "Vehicle density is low and average speed is high in zone_A."
  }],
  "safety": [{
    "severity": "high",
    "action": "Initiate crowd dispersal protocols and open all emergency exits at the station.",
    "dispatch_patrol": true,
    "alert_type": "crowd_control",
    "reason": "Crowd density of 0.99 indicates a critical crush risk."
  }]
}
```

---

### 5. Master Orchestrator Directive
`GET /orchestrator/latest`
Returns the consolidated smart city command, cross-domain correlations, and resolved conflicts.

**Response:**
```json
{
  "overall_city_status": "elevated",
  "conflicts_detected": [],
  "correlations_detected": [
    "High crowd density at station correlates with elevated waste bin levels in vicinity."
  ],
  "unified_actions": [
    "Dispatch crowd control unit to station sector 4.",
    "Reroute incoming buses away from central plaza to prevent bottle-necking."
  ],
  "priority_domain": "safety",
  "summary": "Public safety alert active at station; transport rerouting in effect."
}
```

---

### 6. Interactive City Chat
`POST /chat`
Conversational endpoint with full context awareness of real-time city state.

**Request Body:**
```json
{
  "message": "Is the city facing any critical issues right now and what is being done?",
  "show_thinking": false,
  "max_tokens": 1024
}
```

**Response:**
```json
{
  "reply": "The city is currently operating at an ELEVATED status due to a critical crowd density surge (0.99) at the central station. Public safety agents have already dispatched crowd control units and activated emergency exit protocols."
}
```

---

### 7. ML Anomaly Check
`GET /anomaly/{domain}`
Passes the latest sensor reading through the online `IsolationForest` pipeline (`traffic`, `energy`, `environment`).

**Response:**
```json
{
  "domain": "energy",
  "reading": {
    "grid_load_pct": 98.4,
    "voltage_v": 211.2,
    "kwh_consumed": 950.1
  },
  "anomaly_result": {
    "anomaly": true,
    "score": -0.284,
    "note": "abnormal power spike detected"
  }
}
```

---

## 📡 Real-time WebSockets

| Endpoint | Protocol | Description |
| :--- | :--- | :--- |
| `/ws/city-feed` | `WS` | Broadcasts real-time master orchestrator decisions whenever synthesized. |
| `/ws/sensors` | `WS` | Broadcasts all 5 sensor telemetry streams continuously. |
| `/ws/chat-stream` | `WS` | Token-by-token streaming chat endpoint with optional reasoning traces. |

**Example WebSocket Client (JavaScript):**
```javascript
const socket = new WebSocket('ws://localhost:8001/ws/city-feed');

socket.onmessage = (event) => {
  const command = JSON.parse(event.data);
  console.log('City Directive:', command.overall_city_status, command.unified_actions);
};
```

---

## 🧪 Testing & Verification Guide

### Quick Health & Endpoint Validation (PowerShell)

```powershell
# 1. Verify health
Invoke-RestMethod -Uri "http://localhost:8001/health"

# 2. Ask city assistant
$body = '{"message": "Summarize traffic and safety status."}'
(Invoke-RestMethod -Uri "http://localhost:8001/chat" -Method POST -ContentType "application/json" -Body $body).reply

# 3. Check live orchestrator commands
Invoke-RestMethod -Uri "http://localhost:8001/orchestrator/latest"
```

### Automated API Tester Tool

The repository includes an interactive tester utility:

```bash
python test_api.py
```
This utility validates your Groq and NVIDIA credentials and automatically updates your `.env` configuration.

---

## 📂 Project Structure

```
urbanmind/
├── agents/
│   ├── __init__.py
│   ├── base.py              # BaseAgent with rate-limiting semaphore & scheduling
│   ├── orchestrator.py      # Master Orchestrator Agent (cross-domain synthesis)
│   └── specialists.py       # Traffic, Energy, Safety, Environment, Waste Agents
├── api/
│   ├── __init__.py
│   └── routes.py            # REST endpoints and WebSocket stream handlers
├── core/
│   ├── __init__.py
│   ├── config.py            # Pydantic Settings & environment loader
│   ├── event_bus.py         # In-memory async pub/sub EventBus
│   ├── llm.py               # Provider router, SSE streaming parser, Groq & NVIDIA clients
│   └── sensor_simulator.py  # Simulated IoT sensor data emitter
├── ml/
│   ├── __init__.py
│   └── anomaly.py           # scikit-learn IsolationForest online anomaly detectors
├── .env.example             # Template for API credentials and runtime tuning
├── main.py                  # Application entry point & lifespan manager
├── requirements.txt         # Project dependencies
├── test_api.py              # Interactive API key verification utility
└── README.md                # Project documentation
```

---

## ❓ Troubleshooting & FAQs

#### 1. Error: `429 Too Many Requests`
- **Cause**: Concurrent requests exceeding rate limits on free cloud LLM tiers.
- **Solution**: The included `BaseAgent` uses an `asyncio.Semaphore(1)` to serialize requests with a 3-second cooldown. Stagger intervals via `ORCHESTRATOR_INTERVAL=60`.

#### 2. Error: `Address already in use (Port 8000/8001)`
- **Solution**: Set `PORT=8002` in your `.env` or run directly with uvicorn:
  ```bash
  uvicorn main:app --port 8002 --reload
  ```

#### 3. Error: `httpx.ReadTimeout`
- **Solution**: When using deep reasoning models like `moonshotai/kimi-k3`, initial tokens can take 30–60s. For sub-second response times, ensure `PROVIDER=groq` is configured in `.env`.

---

## 🏆 Hackathon Demo Walkthrough

1. **Start the backend**: Run `python main.py`. Point the judges to `http://localhost:8001/docs`.
2. **Demonstrate Telemetry**: Show `GET /sensors/latest` refreshing dynamically with live city metrics.
3. **Show Multi-Agent Intelligence**: Call `GET /decisions/latest` to show distinct LLM reasoning from all 5 domain agents.
4. **Show Cross-Domain Orchestration**: Call `GET /orchestrator/latest` to highlight how the system detects conflicts and generates unified municipal directives.
5. **Interactive Live Chat**: Post a natural question to `POST /chat` (e.g., *"Which sector needs immediate police attention?"*) and watch UrbanMind answer using real-time sensor context.

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.
