# AutoStream AI Sales & Lead Generation Agent

## 📌 Project Overview
AutoStream AI Agent is an intelligent conversational agent built using **Python and LangGraph**.  
The agent answers product and pricing queries using a **JSON-based knowledge base** and captures **high-intent leads** by collecting user details such as name, email, and content platform.

This project simulates a **real-world SaaS sales assistant** that can be deployed on chat interfaces like websites or WhatsApp.

---

## 🚀 Features
- Intent detection (Greeting, Product Query, High Intent)
- Pricing & plan explanation using Knowledge Base (RAG-style)
- High-intent user detection (e.g., “I want to try Pro”)
- Automated lead collection flow:
  - Name
  - Email
  - Content platform
- Mock lead capture for backend integration
- Graph-based conversation flow using LangGraph

---

## 🧠 Architecture Overview
The agent follows a **state-driven conversational architecture** using LangGraph.

### Nodes:
1. **Intent Node**
   - Detects user intent using keyword-based logic.
   - Routes the conversation accordingly.

2. **Product Node**
   - Handles pricing and feature queries.
   - Fetches responses from `knowledge_base.json`.
   - Prompts user for plan selection.

3. **Lead Node**
   - Activated for high-intent users.
   - Collects name, email, and platform.
   - Calls `mock_lead_capture()` to simulate backend integration.

---

## 📂 Project Structure

project/
│
├── app/
│ ├── nodes.py
│ ├── state.py
│ ├── intent_detector.py
│ ├── rag.py
│ └── lead_manager.py
│
├── data/
│ └── knowledge_base.json
│
├── tools/
│ └── lead_capture.py
│
├── main.py
├── requirements.txt
└── README.md



---

## 📊 Knowledge Base (RAG)
The agent uses a JSON knowledge base containing:
- Pricing plans (Basic & Pro)
- Features
- Resolution limits
- Support policies
- Refund policy

This allows easy updates without changing the core logic.

---

## ▶️ How to Run Locally

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
