🩺 Heallio
AI-Powered Context-Aware Health Assistant

Heallio is a hybrid medical assistant platform that combines regex-based medical vital extraction with LLM-powered intelligent health assistance to provide fast, personalized, and token-efficient healthcare interactions.

The system is designed to minimize unnecessary LLM context usage by implementing:

intelligent query classification,
selective vital retrieval,
session-based memory,
and optimized prompt generation.

🚀 Features
📄 Upload and manage medical reports
⚡ Regex-based vital extraction engine
🧠 LLM-powered personalized health assistance
🎯 Intelligent query classification
⚡ Context-aware retrieval using O(1) lookup
💬 Session-based conversation memory
💸 Token-efficient prompt generation
📅 Appointment & medication reminder support
💧 BMI, sleep, and water tracking utilities *(In Progress)

🏗️ System Architecture
User Query
   ↓
LLM Query Classifier
   ↓
Identify Required Vitals
   ↓
Context Map (O(1) Lookup)
   ↓
Missing → Fetch from PostgreSQL
   ↓
Build Context JSON + Conversation Summary
   ↓
LLM Response Generation
   ↓
Update Session Context

⚙️ Tech Stack
Frontend
React.js
Vite
Tailwind CSS
Backend
FastAPI
Python
Database
PostgreSQL
AI/ML
Groq LLaMA 3.1
Regex-based NLP pipeline

🧠 Core Innovations
🔹 Hybrid Extraction Pipeline

Uses deterministic regex extraction for fast and accurate vital parsing while reducing LLM dependency.

🔹 Context-Aware Retrieval

Only relevant vitals are retrieved and passed to the LLM, significantly reducing token usage.

🔹 O(1) Context Lookup

Implements a HashMap-based context map for extremely fast session-level retrieval.

🔹 Conversation Summary Memory

Maintains:

issues
observations
advice_given

to provide stateful and personalized responses.

📊 Optimization Achievements
✅ Improved extraction accuracy from 12/15 → 15/15 vitals
✅ Reduced unnecessary LLM context transfer
✅ Faster response generation
✅ Lower token consumption
✅ Stateful conversations without full chat history

🗂️ Project Structure
Heallio/
│
├── frontend/
├── backend/
├── database/
├── vital_extractor/
├── llm_pipeline/
├── context_manager/
└── README.md

🛠️ Installation
Clone Repository
git clone https://github.com/SayMyGitName/heallio.git
cd heallio

Frontend Setup
cd frontend
npm install
npm run dev

Backend Setup
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

👨‍💻 Authors
Satvik Mishra
Team Heallio

📜 License
This project is developed for academic and research purposes.
