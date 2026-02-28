# 🚆 Railway Passenger Information & Station Process Explainer Bot

A Generative AI chatbot that explains railway station and passenger processes. Built with **Google Gemini Flash**, **Python**, and **Streamlit**.

> **AI Avengers** — AI Hackathon Project

---

## What It Does

This bot helps passengers understand railway processes by explaining:

- **Ticket Types** — General, Reserved, Waitlisted, RAC, Tatkal, Season Pass, and more
- **Boarding Rules** — ID requirements, luggage limits, coach identification, safety rules
- **Platform Usage** — Platform numbering, coach position indicators, foot overbridges
- **Station Facilities** — Waiting rooms, cloak rooms, food courts, Wi-Fi, medical aid
- **Railway Rules** — Ticketing laws, refund policies, conduct rules, complaint filing

## What It Does NOT Do

- Book, modify, or cancel tickets
- Calculate fares
- Provide real-time train tracking
- Predict arrival/departure times

---

## Tech Stack

| Component        | Technology                  |
| ---------------- | --------------------------- |
| LLM              | Google Gemini 2.0 Flash     |
| API              | Google AI Studio API        |
| Frontend         | Streamlit                   |
| Language         | Python                      |
| Knowledge Base   | Structured Python module    |

---

## Project Structure

```
AI Avengers/
├── app.py              # Streamlit web application
├── gemini_api.py       # Gemini Flash API integration & system prompt
├── knowledge_base.py   # Railway knowledge base (retrieval context)
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── README.md           # Project documentation
```

---

## Setup & Run

### Prerequisites

- Python 3.9+
- A Google AI Studio API key ([Get one free here](https://aistudio.google.com/apikey))

### Installation

```bash
# 1. Clone or navigate to the project directory
cd "AI Avengers"

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

### Usage

1. Open the app in your browser (Streamlit will show the URL, typically `http://localhost:8501`).
2. Enter your **Google AI Studio API key** in the sidebar.
3. Ask any question about railway processes — or click a sample question to get started.

---

## Sample Queries

| # | Query                                          |
|---|------------------------------------------------|
| 1 | Explain different railway ticket types          |
| 2 | What are boarding rules at major stations?      |
| 3 | Explain platform numbering and usage            |
| 4 | What facilities are available at stations?      |
| 5 | What are the classes of travel in Indian Railways? |
| 6 | What safety rules should passengers follow?     |
| 7 | Tell me about Tatkal ticket booking             |
| 8 | What are the rules regarding luggage on trains? |

---

## Architecture

```
User Question
      │
      ▼
┌──────────────┐
│  Streamlit   │  ◄── Frontend UI
│    App       │
└──────┬───────┘
       │
       ▼
┌──────────────┐     ┌──────────────────┐
│  Retriever   │────►│  Knowledge Base  │
│  (keyword)   │     │  (structured     │
│              │     │   Python data)   │
└──────┬───────┘     └──────────────────┘
       │
       │  context + query
       ▼
┌──────────────┐
│  Gemini      │  ◄── System prompt restricts
│  Flash API   │      to explanation-only
└──────┬───────┘
       │
       ▼
   Response
```

---

## Team

**AI Avengers** — Hackathon Team

---

## License

This project is built for educational and hackathon purposes.
