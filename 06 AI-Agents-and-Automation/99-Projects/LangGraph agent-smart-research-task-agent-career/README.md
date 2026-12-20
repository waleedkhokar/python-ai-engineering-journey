# Smart Research and Task Agent using LangGraph

**Student:** Waleed Khokhar  
**Title:** Full-Stack AI Engineer | Agentic AI Developer | AI Automation Engineer | LLM & RAG Application Developer  
**Education:** BS Computer Science  
**Email:** waleedkhokharbusiness@gmail.com  
**GitHub:** https://github.com/waleedkhokar  
**Portfolio:** https://waledkhokar.vercel.app/  
**Domain:** Career (AI Engineering Career Agent)

## What this agent does
A LangGraph agent that researches latest career/AI news, explains concepts,
calculates, checks date/time in any time zone, manages notes, and creates
career learning roadmaps — in one conversation, with memory and streaming.

## All 6 mandatory tools
1. **Tavily Search** (`tavily_search`) — real-time information with source links.
2. **Wikipedia** (`wikipedia_search`) — background knowledge and main concepts.
3. **Calculator** (`calculator`) — safe multi-step calculations using Python
   AST, without unrestricted `eval()`.
4. **Date and Time** (`get_current_datetime`) — current date, time and day
   for any time zone, plus days left until the end of the month.
5. **Notes Manager** (`notes_manager`) — save, list, search and delete notes
   in `notes.json`.
6. **Custom Tool** (`career_roadmap_planner`) — Career domain tool that makes
   a day-wise learning roadmap for an AI engineering skill.

LangGraph workflow: `START -> chatbot -> tools -> chatbot -> END`, with
`MemorySaver` conversation memory, streaming responses, and a personalized
system message.

## How to run in VS Code
1. Open this folder in VS Code.
2. Open Terminal in VS Code: **Terminal -> New Terminal**.
3. Install libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Open `.env` and replace the two placeholder values with your own keys:
   - `GROQ_API_KEY=` your Groq key
   - `TAVILY_API_KEY=` your Tavily key
5. Test tools without API keys first:
   ```bash
   python main.py --demo-tools
   ```
6. Run the agent:
   ```bash
   python main.py
   ```
7. For the challenge scenario, type `challenge` and press Enter, or run:
   ```bash
   python main.py --challenge
   ```

## Challenge scenario
> Search for the latest news in my field, explain the main concept using
> Wikipedia, calculate how many days are left until the end of this month,
> and save a summary to my notes.

The agent uses Tavily for latest AI/career news with source links, Wikipedia
for the main concept, Date/Time + Calculator for days left in the month, and
Notes Manager to save the summary.

## Test questions
1. `challenge`
2. What is the latest news in AI today? Give source links.
3. Explain LangGraph using Wikipedia.
4. Calculate (1250 * 8 + 500) / 25.
5. What is the current date, time and day in Asia/Karachi and Europe/London?
6. Save a note titled "AI Career" with content "Learn LangGraph and RAG."
7. List my notes. / Search my notes for LangGraph. / Delete note "AI Career".
8. Make a 30-day career roadmap for LangGraph, 2 hours per day.
9. My name is Waleed and I love LangGraph. → then: What is my name and what do I love?

## Files
- `main.py` — complete LangGraph agent with all 6 tools.
- `requirements.txt` — Python libraries.
- `.env.example` — example key file format.
- `README.md` — this file.
- `notes.json` — created automatically when the first note is saved.
