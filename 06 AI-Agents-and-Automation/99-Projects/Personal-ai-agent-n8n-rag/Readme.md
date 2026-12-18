
<div align="center">

# 🤖 Waleed Personal AI Agent

A personal AI agent built with **n8n** that answers questions about **Waleed Khokhar** — education, skills, projects, experience, certificates, achievements, interests, and contact information.

It combines **Structured RAG** from Google Sheets, **Unstructured RAG** from CV/certificates/projects PDF documents, **Tavily Search** for latest information, and an **LLM chat model** with conversation memory.

[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://waledkhokar.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/waleedkhokhar)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/waleedkhokhar)

</div>

---

## 🚀 About This Agent

**Waleed Personal AI Agent** is an AI automation project that works like a smart personal assistant for my portfolio.

A visitor asks a question through the website chatbot or webhook. The agent reads my structured personal information from Google Sheets, searches my CV/certificates/projects documents when needed, uses Tavily Search for latest or real-time information, and replies in simple, clear English.

**The agent can answer questions like:**

- Who is Waleed Khokhar?
- What are his education and skills?
- What projects has he built?
- Tell me about his certificates and CV.
- What is the latest news in AI today?
- How can I contact him?

**How it works:**

```
Website chatbot / Webhook question
   → n8n Webhook
   → Google Sheets Structured RAG
   → Code node builds RAG context
   → AI Agent + Groq LLM + Conversation Memory
   → Simple Vector Store document search when needed
   → Tavily Search for latest information when needed
   → Respond to Webhook with final answer
```

---

## 💡 Why It's Helpful

- 💬 **Personal portfolio assistant** — answers visitor questions about me instantly
- 📊 **Structured RAG** — reads clean personal data from Google Sheets
- 📚 **Unstructured RAG** — searches CV, certificates, training, and project PDF documents
- 🌐 **Latest information** — uses Tavily Search API for real-time questions
- 🧠 **LLM-powered answers** — Groq chat model generates friendly, clear replies
- 🗂️ **Conversation memory** — remembers follow-up questions in the same session
- 🔐 **Safe setup** — API keys stay inside n8n credentials, not in GitHub files
- 🧩 **Reusable workflow** — import the n8n JSON workflows and connect your own accounts/keys

---

## 🛠 Tech Stack

<div align="center">

![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![Google Sheets](https://img.shields.io/badge/Google_Sheets-34A853?style=for-the-badge&logo=googlesheets&logoColor=white)
![Google Drive](https://img.shields.io/badge/Google_Drive-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white)
![Tavily](https://img.shields.io/badge/Tavily_Search-000000?style=for-the-badge&logo=searxng&logoColor=white)

</div>

| Layer | Tool |
|---|---|
| Automation / Agent workflow | n8n |
| Structured RAG | Google Sheets personal information |
| Unstructured RAG | CV, certificates, training, and projects PDF |
| Document storage | Google Drive |
| Embeddings | Google Gemini `models/gemini-embedding-001` |
| Vector store | n8n Simple Vector Store / In-Memory Vector Store |
| LLM / Chat model | Groq Chat Model |
| Real-time search | Tavily Search API |
| Memory | Window Buffer Memory with `sessionId` |
| Website | Existing portfolio website with chatbot |

---

## 📸 Screenshots

| Main AI Agent Workflow | Document Ingestion Workflow |
| :---: | :---: |
| ![Main AI Agent Workflow](screenshots/agent.png) | ![Document Ingestion Workflow](screenshots/agent2.png) |

| Terminal Test Answer | Personal Website |
| :---: | :---: |
| ![Terminal Test Answer](screenshots/terminal.png) | ![Personal Website](screenshots/website.png) |

---

## 🧩 Five Technologies Integrated

1. **n8n** — workflow automation and AI Agent orchestration
2. **Structured RAG** — Google Sheets with personal information
3. **Unstructured RAG** — CV, certificates, training, and projects PDF documents
4. **Tavily Search API** — latest and real-time internet search
5. **LLM / Chat Model** — Groq model for final answer generation

---

## 🏗️ Workflows

### 1. Main AI Agent Workflow

```
Webhook
  → Google Sheets - Structured RAG
  → Code - Build RAG Context
  → AI Agent
      ├─ Groq Chat Model
      ├─ Window Buffer Memory
      ├─ HTTP Request Tool - Tavily Search
      └─ Simple Vector Store - Document Search
             └─ Embeddings Google Gemini
  → Respond to Webhook
```

### 2. Document Ingestion Workflow

```
Manual Trigger
  → Google Drive - List PDFs
  → Google Drive - Download PDF
  → Extract From File - PDF
  → Simple Vector Store / In-Memory Vector Store - Insert Documents
      ├─ Default Data Loader
      ├─ Recursive Character Text Splitter
      └─ Embeddings Google Gemini
```

> **Important:** The in-memory vector store resets when n8n restarts. Run the **Document Ingestion** workflow again before demo/testing.

---

## 📁 Repository Structure

```
Personal-ai-agent-n8n-rag/
├── README.md
├── workflows/
│   ├── 1-main-ai-agent-workflow.json
│   └── 2-document-ingestion-workflow.json
├── google-sheet/
│   └── personal-info.csv
├── documents/
│   └── Waleed-Complete-Profile.pdf
└── screenshots/
    ├── agent.png
    ├── agent2.png
    ├── terminal.png
    └── website.png
```

---

## ⚙️ Setup Guide

### Step 1: Create Google Sheet
Import `google-sheet/personal-info.csv` into Google Sheets.  
Keep columns: **Category, Topic, Details**.  
Share the Sheet with anyone-with-link viewer access if needed for submission/demo.

### Step 2: Upload Documents
Upload `documents/Waleed-Complete-Profile.pdf` to Google Drive.  
This one PDF contains CV, projects, achievements, certificates, and training information.  
Keep only the correct PDF in the Drive folder for ingestion.

### Step 3: Import n8n Workflows
1. Create a blank workflow in n8n.
2. Import `workflows/2-document-ingestion-workflow.json`.
3. Create another blank workflow.
4. Import `workflows/1-main-ai-agent-workflow.json`.

### Step 4: Connect Credentials
Connect your own credentials inside n8n only:
- Google Drive account
- Google Sheets account
- Google Gemini API account for embeddings
- Groq account for chat model
- Tavily API key in the HTTP Request Tool Authorization header

> Never commit real API keys to GitHub.

### Step 5: Configure Embeddings
Use the same embedding model in both workflows:

```
models/gemini-embedding-001
```

If the model list does not accept it, use **Expression mode**:

```
{{ 'models/gemini-embedding-001' }}
```

### Step 6: Run Document Ingestion
Open the Document Ingestion workflow, select the correct Google Drive PDF, click **Execute**, and confirm all nodes are green and document chunks are inserted into the vector store.

### Step 7: Configure Main Workflow
Select the correct Google Sheet document and sheet tab. Confirm Google Sheets returns `personal-info` rows. Confirm Simple Vector Store Memory Key matches the ingestion workflow Memory Key exactly. Confirm Tavily HTTP Request Tool is connected to AI Agent. Click **Publish**.

### Step 8: Test Webhook
Production webhook format:

```bash
curl -s -X POST "YOUR_N8N_PRODUCTION_WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d '{"message":"Who is Waleed Khokhar?","sessionId":"demo-1"}'
```

Expected response:

```json
{
  "answer": "..."
}
```

---

## ✅ Test Questions

| Question | Feature Tested |
|---|---|
| Who is Waleed Khokhar? | Google Sheets Structured RAG + LLM |
| What are his education and skills? | Google Sheets Structured RAG |
| What projects has he built? | Google Sheets + documents |
| Search his documents and tell me about his certificates and CV. | Unstructured RAG documents |
| What is the latest news in AI today? | Tavily Search API |
| And how can I contact him? | Conversation memory + contact info |

---

## 🌐 Personal Website

My existing portfolio website contains:
- About Me
- Education and Skills
- Experience and Projects
- Achievements and Interests
- Contact Information
- AI chatbot

**Website:** https://waledkhokar.vercel.app/  
**Google Sheet:** Add your Google Sheet link here.  
**Documents Folder:** Add your Google Drive documents folder link here.

---

## 🔐 Security Notes

- Do not upload real API keys to GitHub.
- Do not submit a workflow exported from n8n after inserting a real Tavily key.
- Use placeholder workflow JSON files in the repository.
- Each user should connect their own Google, Groq, Gemini, and Tavily credentials inside n8n.
- Rotate any API key if it was shared in a screenshot or public file.

---

## 👨‍💻 Developer

**Waleed Khokhar** — *Full-Stack AI Engineer*

Full-Stack Developer with 1+ year of experience building scalable **web applications** and **mobile apps (Android & iOS)** with AI-powered features. Specializing in intelligent AI solutions using **Generative AI, LLMs, Agentic AI, RAG, and LangChain automation**, alongside strong proficiency in **React Native, Next.js, Python & FastAPI, and the MERN stack** for building modern, production-ready mobile & web apps.

[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://waledkhokar.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/waleedkhokhar)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/waleedkhokhar)

⭐ **If you liked this project, drop a ⭐ on the repo and share it with others!**
