
# 🤖 Persona-Adaptive Customer Support Agent

## 📌 Overview
This project is an AI-powered **Persona-Adaptive Customer Support Agent** that dynamically adjusts its responses based on the user's persona. It leverages **LLMs, RAG (Retrieval-Augmented Generation), and prompt engineering** to provide intelligent, context-aware, and tone-adaptive support.

---

## 🎯 Key Features

### 🧠 Persona Detection
Automatically classifies user queries into:
- Technical Expert 👨‍💻
- Frustrated User 😡
- Business Executive 👔

---

### 📚 Knowledge Base Retrieval (RAG)
- Uses a vector database (ChromaDB)
- Retrieves relevant information from a custom knowledge base
- Ensures responses are **context-aware and grounded**

---

### 🎭 Tone Adaptation
Responses are dynamically tailored based on persona:
- **Technical Expert** → Detailed, technical explanations  
- **Frustrated User** → Empathetic, calming tone  
- **Business Executive** → Concise, outcome-focused  

---

### 🚨 Escalation Mechanism
- Detects critical or sensitive queries
- Escalates to a human agent when needed
- Provides structured **context handoff** including:
  - Persona
  - User query
  - Response summary

---

## 🏗️ Architecture


User Input (Streamlit UI)
↓
Persona Detection (Groq LLM)
↓
RAG Retrieval (ChromaDB + Embeddings)
↓
Response Generation (Tone Adaptation)
↓
Escalation Check
↓
Final Response (UI)


---

## ⚙️ Tech Stack

- **Frontend & Backend:** Streamlit  
- **LLM:** Groq (LLaMA3)  
- **Framework:** LangChain  
- **Vector DB:** ChromaDB  
- **Embeddings:** FastEmbed  
- **Language:** Python  

---

## 📁 Project Structure


project/
│
├── streamlit_app.py
├── kb/
│ └── data.txt
├── .env
├── config.py
├── requirements.txt
└── README.md


---

## 🚀 How to Run

### 1️⃣ Clone the repository
```bash
git clone <your-repo-link>
cd project
2️⃣ Install dependencies
pip install -r requirements.txt
3️⃣ Add your Groq API key

Create a .env file:

GROQ_API_KEY=your_api_key_here
4️⃣ Run the application
streamlit run streamlit_app.py
🧪 Example Use Cases
👨‍💻 Technical Query

Input:

Why API returning 500 error?

Output:

Detailed explanation

Debugging steps

😡 Frustrated User

Input:

I am really frustrated, nothing is working

Output:

Empathetic tone

Step-by-step help

Escalation if needed

👔 Business Executive

Input:

How will this impact delivery timelines?

Output:

Concise

Business-focused response

🧠 Key Design Decisions

Used RAG to ensure factual and grounded responses

Implemented persona-aware prompting for dynamic tone adaptation

Designed LLM-based escalation logic for real-world reliability

Used Streamlit caching for performance optimization

📈 Future Improvements

Multi-turn conversation memory

Advanced analytics dashboard (persona distribution, escalation rate)

Integration with real customer support systems

Confidence scoring for persona detection

🎯 Conclusion

This system demonstrates how LLMs + RAG + persona modeling can be combined to build intelligent, human-like customer support systems that are both efficient and user-centric.

👤 Author

Yash Sharma


---

# 📦 ✅ requirements.txt

```txt
streamlit
langchain
langchain-core
langchain-community
langchain-groq
chromadb
fastembed
python-dotenv
requests


screenshots

<img width="1294" height="612" alt="image" src="https://github.com/user-attachments/assets/7433db0c-8cdc-40e1-a759-0ed07f63d315" />
