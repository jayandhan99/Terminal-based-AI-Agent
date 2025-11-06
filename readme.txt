===========================================================
             LANGCHAIN TOOLS AGENT - PROJECT OVERVIEW
===========================================================

OBJECTIVE
-----------------------------------------------------------
A lightweight, terminal-based AI agent that integrates
LangChain tools with APIs for:

 - Tavily Search – real-time web search
 - Math Evaluation – evaluates expressions safely
 - Ticker Info – mock stock data lookup

If the LLM (OpenRouter) is unavailable, the agent
automatically switches to a tools-only mode.

-----------------------------------------------------------
SYSTEM ARCHITECTURE
-----------------------------------------------------------
User  -->  main.py  -->  agent.py  -->  tools.py
                       |
                       -->  APIs (.env keys)


MODULE DETAILS
-----------------------------------------------------------
main.py
 - Acts as the controller / entry point.
 - Runs the terminal chat loop.
 - Handles user input and displays agent responses.

agent.py
 - The brain of the system.
 - Loads .env credentials (OpenRouter, Tavily).
 - Initializes the tools and connects to OpenRouter.
 - Routes requests to the correct tool or LLM.
 - Maintains conversation history.
 - Switches to fallback "tools-only" mode if LLM is offline.

tools.py
 - Defines the reusable LangChain tools:
     1. TavilySearchTool  - Performs Tavily web search.
     2. MathTool          - Evaluates simple math expressions.
     3. TickerInfoTool    - Returns mock stock info.
 - Each tool has its own description, schema, and run() method.

.env
 - Configuration file that stores secure API keys.
   Example:
     OPENROUTER_API_KEY="sk-or-your-openrouter-key"
     TAVILY_API_KEY="your-tavily-key"


-----------------------------------------------------------
WORKFLOW OVERVIEW
-----------------------------------------------------------
1. User enters a prompt in the terminal.
2. agent.py decides whether to:
     - Use a tool (math, search, ticker)
     - Or call the OpenRouter LLM.
3. The corresponding module runs and returns a result.
4. main.py prints the result back in the terminal.


-----------------------------------------------------------
SAMPLE INTERACTION
-----------------------------------------------------------
🧠  LangChain Tools Agent (Terminal Version)
Type 'exit' or 'quit' to stop.

You: hi there!
Agent: Hello! How can I help you today?

You: calculate 23 * 54
Agent: [MathTool] → 1242

You: search latest AI news
Agent: [SearchTool] → (Tavily search results)

You: ticker AAPL
Agent: [TickerInfo] → AAPL - Price: 182.12, Change: +0.5%

You: quit
👋 Goodbye!


-----------------------------------------------------------
INSTALLATION
-----------------------------------------------------------
1. Install dependencies:
   pip install langchain langchain-core langchain-community langchain-openai tavily-python python-dotenv rich

2. Run the application:
   python main.py


-----------------------------------------------------------
FALLBACK MODE
-----------------------------------------------------------
If OpenRouter returns an authentication error (401) or times out:
 - The agent switches to "Tools-Only" mode automatically.
 - All local tools remain functional (Math, Search, Ticker).
 - The LLM response will show:
     ⚠️  LLM offline — continuing in tools-only mode.


-----------------------------------------------------------
CREDITS
-----------------------------------------------------------
Developed using:
 - LangChain (v0.3)
 - OpenRouter API
 - Tavily API

Author:
   Bharathwaj (Jayandhan Senthil Murugan)
   Illinois Institute of Technology, Chicago
===========================================================
