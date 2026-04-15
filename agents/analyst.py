from config import get_generator_llm
from tools.pandas_tool import analyze_data
from tools.pandas_tool import read_data
from tools.tool_map import TOOLS
import json
import re
def parse_tool(text):
    text = re.sub(r" ```json|```", "", text ).strip()
    return json.loads(text)



def analyst_agent(state):
    llm = get_generator_llm()
    query = state["query"]

    prompt = f"""
    You are a data analyst.

    Select the BEST tool for the query.

    Available tools:
    - average_sales
    - sales_trend
    - total_profit
    - summary

    Return ONLY JSON:
    {{
        "tool": "tool_name",
        "reason": "why this tool is selected"
    }}




    Query: {query}

    """  

    response = llm.invoke(prompt)

    parsed = parse_tool(response.content)

    tool_name = parsed['tool']

    if tool_name in TOOLS:
        result = TOOLS[tool_name]()
    else:
        result = 'Invalid tool selected'
    
    if tool_name not in TOOLS:
        return {
            "analysis": "Could not determine correct analysis",
            "tool_used": "none",
            "tool_reason": "LLM could not confidently select tool"
    }