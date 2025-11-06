# tools.py
from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import math
import requests
import os


# ---------- 1. Tavily Search Tool ----------
class TavilyInput(BaseModel):
    query: str = Field(..., description="Search query for the Tavily API")


class TavilySearchTool(BaseTool):
    name: str = "tavily_search"
    description: str = "Performs a web search using the Tavily API and returns top results."
    args_schema: Type[BaseModel] = TavilyInput

    def _run(self, query: str) -> str:
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return "TAVILY_API_KEY not found. Please set it in .env."

        try:
            url = "https://api.tavily.com/search"
            payload = {"api_key": api_key, "query": query, "num_results": 3}
            response = requests.post(url, json=payload, timeout=10)

            if response.status_code != 200:
                return f"Tavily API error: {response.status_code} - {response.text}"

            data = response.json()
            results = [r.get("content", "") for r in data.get("results", [])]
            return "\n".join(results) if results else "No results found."

        except Exception as e:
            return f"Tavily search failed: {e}"

    def _arun(self, query: str):
        raise NotImplementedError("Async not supported yet.")


# ---------- 2. Math Evaluation Tool ----------
class MathInput(BaseModel):
    expression: str = Field(..., description="Math expression to evaluate safely")


class MathTool(BaseTool):
    name: str = "math_tool"
    description: str = "Evaluates simple mathematical expressions."
    args_schema: Type[BaseModel] = MathInput

    def _run(self, expression: str) -> str:
        try:
            # 🧹 Clean up extra words like 'calculate' or 'compute'
            expr = expression.lower().replace("calculate", "").replace("compute", "").strip()

            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            result = eval(expr, {"__builtins__": {}}, allowed_names)
            return str(result)

        except Exception as e:
            return f"Error evaluating expression: {e}"

    def _arun(self, expression: str):
        raise NotImplementedError("Async not supported yet.")


# ---------- 3. Custom Mock Tool ----------
class TickerInput(BaseModel):
    symbol: str = Field(..., description="Stock ticker symbol, e.g., AAPL or TSLA")


class TickerInfoTool(BaseTool):
    name: str = "ticker_info"
    description: str = "Returns mock stock information for a ticker symbol."
    args_schema: Type[BaseModel] = TickerInput

    def _run(self, symbol: str) -> str:
        fake_data = {
            "AAPL": {"price": 182.12, "change": "+0.5%"},
            "TSLA": {"price": 235.44, "change": "-1.2%"},
            "GOOG": {"price": 129.76, "change": "+0.8%"},
        }
        info = fake_data.get(symbol.upper(), {"price": "N/A", "change": "N/A"})
        return f"{symbol.upper()} - Price: {info['price']}, Change: {info['change']}"

    def _arun(self, symbol: str):
        raise NotImplementedError("Async not supported yet.")


# ---------- 4. Tool Registry ----------
def get_tools():
    """Return a list of all available tools."""
    return [TavilySearchTool(), MathTool(), TickerInfoTool()]
