import anthropic

client = anthropic.Anthropic()

def run_market_analyst(intake: dict) -> str:
    """
    Agent 1: Research competitors and market trends for the business.
    Uses Claude with web_search tool.
    Returns a markdown string with competitive analysis.
    """
    tools = [
        {
            "type": "web_search_20250305",
            "name": "web_search"
        }
    ]

    messages = [
        {
            "role": "user",
            "content": f"""You are a market research analyst. Research the competitive landscape for this business:

Business: {intake['business_name']}
Industry: {intake['industry']}
Location: {intake['city']}, Indiana
Description: {intake['business_description']}

Use web search to find:
1. Top 3 local competitors in their area
2. Key industry trends in 2025-2026
3. Market opportunities specific to rural Indiana

Return a structured markdown report with these exact sections:
## Competitive Landscape
## Industry Trends
## Market Opportunities

Keep each section concise — 3-5 bullet points max. Be specific and actionable."""
        }
    ]

    # Agentic loop — keep going until Claude stops using tools
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=2000,
            tools=tools,
            messages=messages
        )

        # If Claude is done, extract the text
        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, 'text'):
                    return block.text
            return "Market analysis unavailable."

        # If Claude wants to use a tool, process it
        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    # web_search results come back automatically
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": "Search executed."
                    })
            messages.append({"role": "user", "content": tool_results})
        else:
            break

    return "Market analysis unavailable."
