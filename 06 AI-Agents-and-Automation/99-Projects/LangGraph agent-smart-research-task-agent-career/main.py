"""
Smart Research and Task Agent using LangGraph
Domain: Career (AI Engineering Career Agent)
Student: Waleed Khokhar - Full-Stack AI Engineer

All 6 mandatory tools:
1. Tavily Search      - real-time information with source links
2. Wikipedia          - background knowledge
3. Calculator         - safe multi-step calculations, no unrestricted eval()
4. Date and Time      - current date, time and day for any time zone
5. Notes Manager      - save, list, search and delete notes
6. Custom Tool        - Career Roadmap Planner for AI engineering skills

Also included: LangGraph StateGraph workflow, conversation memory,
streaming responses, and a personalized system message.
"""

import ast
import calendar
import json
import operator
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

NOTES_FILE = Path(__file__).with_name("notes.json")

SYSTEM_MESSAGE = SystemMessage(content=(
    "You are the Smart Research and Task Agent of Waleed Khokhar, a "
    "Full-Stack AI Engineer. Your domain is Career, especially AI "
    "Engineering, LangGraph, RAG, LLMs, Agentic AI and AI Automation. "
    "Answer in simple, clear English. "
    "Use tavily_search for latest or real-time information and always "
    "show source links. Use wikipedia_search for background knowledge "
    "and main concepts. Use calculator for every calculation. Use "
    "get_current_datetime for current date, time, day, time zones and "
    "days left until the end of the month. Use notes_manager to save, "
    "list, search and delete notes. Use career_roadmap_planner when "
    "Waleed asks for a learning or career plan. "
    "For the challenge scenario, complete all parts in one conversation: "
    "search latest news in his field, explain the main concept with "
    "Wikipedia, calculate days left until the end of this month, then "
    "save a short summary to notes. Never guess latest news, dates or "
    "calculations; always use tools."
))

# ----------------------------------------------------------------------
# 1. TAVILY SEARCH - real-time information with source links
# ----------------------------------------------------------------------
@tool
def tavily_search(query: str) -> str:
    """Search the internet with Tavily for latest or real-time information.
    Returns titles, short content and source links."""
    from langchain_tavily import TavilySearch
    result = TavilySearch(max_results=5, topic="general").invoke({"query": query})
    items = result.get("results", []) if isinstance(result, dict) else []
    if not items:
        return f"No Tavily results found for: {query}"
    lines = [f"Latest search results for: {query}"]
    for i, item in enumerate(items, 1):
        lines.append(f"\n{i}. {item.get('title','Untitled')}")
        lines.append(str(item.get("content", ""))[:500])
        lines.append(f"Source: {item.get('url','')}")
    return "\n".join(lines)

# ----------------------------------------------------------------------
# 2. WIKIPEDIA - background knowledge
# ----------------------------------------------------------------------
@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for background knowledge about a concept, person,
    technology or topic. Use this to explain the main concept."""
    from langchain_community.tools import WikipediaQueryRun
    from langchain_community.utilities import WikipediaAPIWrapper
    wiki = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(
        top_k_results=2, doc_content_chars_max=2500))
    return wiki.invoke(query)

# ----------------------------------------------------------------------
# 3. CALCULATOR - safe, no unrestricted eval()
# ----------------------------------------------------------------------
@tool
def calculator(expression: str) -> str:
    """Calculate a math expression safely. Supports + - * / // % ** and
    brackets, for example '(31 - 20) * 2 + 5'. No eval() is used."""
    allowed = {ast.Add: operator.add, ast.Sub: operator.sub,
               ast.Mult: operator.mul, ast.Div: operator.truediv,
               ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
               ast.Pow: operator.pow, ast.USub: operator.neg,
               ast.UAdd: operator.pos}
    def evaluate(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.left), evaluate(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))
        raise ValueError("Only numbers and + - * / // % ** brackets are allowed.")
    try:
        return f"{expression} = {evaluate(ast.parse(expression, mode='eval').body)}"
    except Exception as error:
        return f"Calculator error: {error}"

# ----------------------------------------------------------------------
# 4. DATE AND TIME - any time zone
# ----------------------------------------------------------------------
@tool
def get_current_datetime(timezone: str = "Asia/Karachi") -> str:
    """Get current date, time and day for a time zone such as
    'Asia/Karachi', 'UTC', 'Europe/London' or 'America/New_York'.
    Also returns the last day of this month and days left until month end."""
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        return (f"Unknown time zone: {timezone}. Use a name like "
                "'Asia/Karachi', 'UTC' or 'Europe/London'.")
    last_day = calendar.monthrange(now.year, now.month)[1]
    return (f"Time zone: {timezone}\n"
            f"Today is {now.strftime('%A, %d %B %Y')}.\n"
            f"Current time is {now.strftime('%I:%M:%S %p')}.\n"
            f"Last day of this month: {last_day} {now.strftime('%B %Y')}.\n"
            f"Days left until the end of this month: {last_day - now.day} "
            f"(calculation: {last_day} - {now.day} = {last_day - now.day}).")

# ----------------------------------------------------------------------
# 5. NOTES MANAGER - save, list, search, delete
# ----------------------------------------------------------------------
def _load_notes():
    if NOTES_FILE.exists():
        try:
            return json.loads(NOTES_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
    return []

def _save_notes(notes):
    NOTES_FILE.write_text(json.dumps(notes, indent=2, ensure_ascii=False),
                          encoding="utf-8")

@tool
def notes_manager(action: str, title: str = "", content: str = "",
                  query: str = "") -> str:
    """Manage notes. action must be one of: save, list, search, delete.
    For save, give title and content. For search, give query.
    For delete, give the exact title."""
    notes = _load_notes()
    action = action.strip().lower()
    if action == "save":
        if not title or not content:
            return "To save a note, title and content are both required."
        notes = [n for n in notes if n["title"].lower() != title.lower()]
        notes.append({"title": title, "content": content,
                      "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
        _save_notes(notes)
        return f"Note saved: {title}"
    if action == "list":
        if not notes:
            return "No notes saved yet."
        return "Saved notes:\n" + "\n".join(
            f"- {n['title']} ({n['saved_at']})" for n in notes)
    if action == "search":
        found = [n for n in notes if query.lower() in
                 (n["title"] + " " + n["content"]).lower()]
        if not found:
            return f"No notes found for: {query}"
        return "\n\n".join(f"{n['title']}\n{n['content']}" for n in found)
    if action == "delete":
        kept = [n for n in notes if n["title"].lower() != title.lower()]
        if len(kept) == len(notes):
            return f"No note found with title: {title}"
        _save_notes(kept)
        return f"Note deleted: {title}"
    return "Invalid action. Use save, list, search or delete."

# ----------------------------------------------------------------------
# 6. CUSTOM TOOL - Career Roadmap Planner (Career domain)
# ----------------------------------------------------------------------
@tool
def career_roadmap_planner(skill: str, days: int = 30,
                           hours_per_day: float = 2) -> str:
    """Create a simple career learning roadmap for an AI engineering skill.
    Give skill name, total days and study hours per day."""
    days = max(7, min(days, 180))
    total_hours = days * hours_per_day
    week = max(1, days // 4)
    return (f"Career Roadmap: {skill}\n"
            f"Total time: {days} days x {hours_per_day} hours/day = "
            f"{total_hours:g} hours.\n"
            f"Phase 1 (days 1-{week}): Learn core concepts and official docs.\n"
            f"Phase 2 (days {week+1}-{week*2}): Build 2 small practice projects.\n"
            f"Phase 3 (days {week*2+1}-{week*3}): Build 1 portfolio project "
            f"and push it to GitHub with a clear README.\n"
            f"Phase 4 (days {week*3+1}-{days}): Revise, write a short post, "
            f"add the project to your portfolio and apply for relevant roles.")

tools = [tavily_search, wikipedia_search, calculator,
         get_current_datetime, notes_manager, career_roadmap_planner]

# ----------------------------------------------------------------------
# LLM - one key in .env is enough (Groq free/fast, or Gemini, or OpenAI)
# ----------------------------------------------------------------------
def get_llm():
    if os.getenv("GROQ_API_KEY"):
        from langchain_groq import ChatGroq
        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        print(f"[Using Groq: {model}]")
        return ChatGroq(model=model, temperature=0.3)
    if os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_GENERATIVE_AI_API_KEY"):
        from langchain_google_genai import ChatGoogleGenerativeAI
        print("[Using Google Gemini: gemini-2.0-flash]")
        return ChatGoogleGenerativeAI(
            model="gemini-2.0-flash", temperature=0.3,
            google_api_key=os.getenv("GOOGLE_API_KEY")
            or os.getenv("GOOGLE_GENERATIVE_AI_API_KEY"))
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        print("[Using OpenAI: gpt-4o-mini]")
        return ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
    raise SystemExit("\nERROR: No LLM API key found in .env\n"
                     "Add ONE line: GROQ_API_KEY=your_key_here\n")

def build_agent():
    if not os.getenv("TAVILY_API_KEY"):
        raise SystemExit("\nERROR: TAVILY_API_KEY is missing in .env\n"
                         "Add: TAVILY_API_KEY=your_key_here\n")
    llm_with_tools = get_llm().bind_tools(tools)
    def chatbot(state: MessagesState):
        messages = state["messages"]
        if not messages or not isinstance(messages[0], SystemMessage):
            messages = [SYSTEM_MESSAGE] + list(messages)
        return {"messages": [llm_with_tools.invoke(messages)]}
    graph = StateGraph(MessagesState)
    graph.add_node("chatbot", chatbot)
    graph.add_node("tools", ToolNode(tools))
    graph.add_edge(START, "chatbot")
    graph.add_conditional_edges("chatbot", tools_condition)
    graph.add_edge("tools", "chatbot")
    return graph.compile(checkpointer=MemorySaver())

CHALLENGE_PROMPT = ("Search for the latest news in my field, explain the main "
    "concept using Wikipedia, calculate how many days are left until the "
    "end of this month, and save a summary to my notes.")

def chat(agent, user_input, config):
    print("\nAssistant: ", end="", flush=True)
    streamed = False
    for chunk, metadata in agent.stream(
            {"messages": [HumanMessage(content=user_input)]},
            config=config, stream_mode="messages"):
        if metadata.get("langgraph_node") == "chatbot" and chunk.content:
            text = chunk.content if isinstance(chunk.content, str) else ""
            if text:
                print(text, end="", flush=True); streamed = True
    if not streamed:
        print("(no response - please try again)", end="")
    print("\n")

def demo_tools():
    """Test tools that do not need API keys."""
    print(calculator.invoke({"expression": "(31 - 20) * 2 + 5"}))
    print(get_current_datetime.invoke({"timezone": "Asia/Karachi"}))
    print(notes_manager.invoke({"action": "save", "title": "Demo Note",
          "content": "LangGraph agent notes manager is working."}))
    print(notes_manager.invoke({"action": "list"}))
    print(notes_manager.invoke({"action": "search", "query": "LangGraph"}))
    print(career_roadmap_planner.invoke(
        {"skill": "LangGraph", "days": 30, "hours_per_day": 2}))

def main():
    if "--demo-tools" in sys.argv:
        demo_tools(); return
    agent = build_agent()
    config = {"configurable": {"thread_id": "waleed-career-agent-1"}}
    print("Smart Research and Task Agent - Career Domain")
    print("Student: Waleed Khokhar, Full-Stack AI Engineer")
    print("Type your question, 'challenge' for the challenge scenario, "
          "or 'exit' to stop.")
    if "--challenge" in sys.argv:
        chat(agent, CHALLENGE_PROMPT, config); return
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye, Waleed!"); break
        if user_input.lower() == "challenge":
            user_input = CHALLENGE_PROMPT
        if user_input:
            chat(agent, user_input, config)

if __name__ == "__main__":
    main()
