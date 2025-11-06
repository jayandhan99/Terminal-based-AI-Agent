# agent.py
import os
import requests
from pathlib import Path
from dotenv import load_dotenv
from rich.console import Console
from langchain_core.messages import HumanMessage, SystemMessage
from tools import get_tools

# ---------- Load environment ----------
load_dotenv(dotenv_path=Path(__file__).parent / ".env")
console = Console()

# ---------- Conversation Agent ----------
class ConversationAgent:
    """Terminal-based AI Agent using Tavily + OpenRouter via direct API calls."""

    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY not found in .env")

        self.tools = get_tools()
        self.history = []

        console.print("[bold green]Agent ready with tools:[/bold green]")
        for t in self.tools:
            console.print(f" - {t.name}: {t.description}")
    # ---- direct OpenRouter call (verified raw request) ----
    def ask_openrouter(self, prompt: str) -> str:
        """Send a chat request directly to OpenRouter API."""
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            # ✅ these two are mandatory and must be valid URLs
            "Referer": "https://github.com/pacma/terminal-agent", 
            "X-Title": "LangChain-Terminal-Agent"
        }

        data = {
            "model": "openai/gpt-3.5-turbo",   # ✅ provider-qualified model name
            "messages": [
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3
        }

        try:
            import json
            import http.client

            # ✅ use low-level HTTPS connection — avoids hidden cookies/certs issues
            conn = http.client.HTTPSConnection("openrouter.ai", 443, timeout=20)
            conn.request("POST", "/api/v1/chat/completions", body=json.dumps(data), headers=headers)
            res = conn.getresponse()

            if res.status != 200:
                return f"Error {res.status}: {res.read().decode()}"

            body = res.read().decode()
            conn.close()
            import json
            msg = json.loads(body)
            return msg["choices"][0]["message"]["content"]

        except Exception as e:
            return f"Request failed: {e}"


    # ---- main routing logic ----
    def run(self, user_input: str) -> str:
        self.history.append({"role": "user", "content": user_input})
        response = ""

        try:
            # Tool routing
            if any(k in user_input.lower() for k in ["calculate", "math", "+", "-", "*", "/"]):
                tool = next(t for t in self.tools if t.name == "math_tool")
                response = f"[MathTool] → {tool.run(user_input)}"

            elif "search" in user_input.lower():
                tool = next(t for t in self.tools if t.name == "tavily_search")
                response = f"[SearchTool] → {tool.run(user_input)}"

            elif "ticker" in user_input.lower() or "stock" in user_input.lower():
                tool = next(t for t in self.tools if t.name == "ticker_info")
                symbol = user_input.split()[-1]
                response = f"[TickerInfo] → {tool.run(symbol)}"

            else:
                response = self.ask_openrouter(user_input)

        except Exception as e:
            response = f"Error: {e}"

        self.history.append({"role": "assistant", "content": response})

        console.print("[bold blue]\nTool invocation trace:[/bold blue]")
        for msg in self.history[-4:]:
            console.print(f"[cyan]{msg['role']}:[/cyan] {msg['content']}")
        console.print()

        return response
