# Fake News Detection WhatsApp Bot

A WhatsApp bot that analyzes forwarded messages and detects potential misinformation using **semantic similarity and deep learning embeddings**.

The system receives messages through WhatsApp, processes them with a **Node.js backend**, analyzes claims with a **Python FastAPI AI service**, and caches results using **Redis**.

---

# System Architecture

```
User (WhatsApp)
        ↓
Twilio Webhook
        ↓
Node.js Express Server
        ↓
Redis Cache
        ↓
Python FastAPI AI Service
        ↓
Sentence Transformer Model
        ↓
Fake News Dataset
```

---

# Features

* WhatsApp chatbot interface
* Semantic similarity detection using transformer embeddings
* Redis caching to speed up repeated queries
* Integration with public fake-news datasets
* Microservice architecture (Node + Python)
* Real-time responses through Twilio

---

# Tech Stack

Backend:

* Node.js
* Express.js

AI Service:

* Python
* FastAPI
* Sentence Transformers
* PyTorch

Database / Cache:

* Redis

Messaging Platform:

* Twilio WhatsApp API

Machine Learning:

* Transformer model:
  `all-MiniLM-L6-v2`

Dataset:

* LIAR fake news dataset

---

# Machine Learning Approach

The bot does **semantic retrieval instead of traditional classification**.

Steps:

1. Convert the incoming message into a **sentence embedding**.
2. Convert all fake claims in the dataset into embeddings.
3. Compute **cosine similarity** between the message and dataset claims.
4. Find the closest claim.
5. If similarity exceeds a threshold, mark it as **Likely Fake**.

Example:

```
User message:
"Vaccines contain microchips"

Closest dataset claim:
"Vaccines have tracking microchips"

Similarity score: 72%
```

---

# Project Structure

```
fake-news-bot
│
├── node-server
│   ├── src
│   │   ├── controllers
│   │   ├── services
│   │   └── routes
│   └── package.json
│
├── ai-service
│   ├── main.py
│   ├── detection.py
│   ├── requirements.txt
│   └── dataset
│
└── README.md
```

---

# Installation

Clone the repository:

```
git clone https://github.com/yourusername/fake-news-bot.git
cd fake-news-bot
```

---

# Setup Node Server

```
cd node-server
npm install
npm run dev
```

---

# Setup AI Service

Create a virtual environment:

```
cd ai-service
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Run FastAPI server:

```
uvicorn main:app --reload --port 8000
```

---

# Run Redis

```
redis-server
```

---

# Running the Bot

Start all services:

```
Node server
FastAPI server
Redis
ngrok
```

Expose the Node server with ngrok:

```
ngrok http 3000
```

Update the Twilio webhook URL.

---

# Example Output

User sends:

```
Aliens built the pyramids
```

Bot response:

```
Analysis: Likely Fake
Confidence: 64%
Closest claim: "Aliens built ancient pyramids"
```

---

# Future Improvements

Possible extensions:

* Vector search using FAISS
* Better misinformation datasets
* User conversation memory
* Fact-checking API integration
* Dashboard for misinformation analytics
* Full cloud deployment

---

# Author

Karthik Gourav

Cybersecurity / AI / Backend Engineering

---

# License

MIT License

