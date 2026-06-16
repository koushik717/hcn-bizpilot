import anthropic
import httpx

client = anthropic.Anthropic()

def fetch_website_content(url: str) -> str:
    """Fetch raw text content from the business website."""
    try:
        if not url.startswith("http"):
            url = "https://" + url
        response = httpx.get(url, timeout=10, follow_redirects=True)
        # Return first 3000 chars of text content
        return response.text[:3000]
    except Exception as e:
        return f"Could not fetch website: {str(e)}"

def run_digital_auditor(intake: dict) -> str:
    """
    Agent 2: Audit the business's digital presence.
    Fetches their website and scores it.
    Returns a markdown string with audit results.
    """
    website_content = ""
    if intake.get("website_url"):
        website_content = fetch_website_content(intake["website_url"])
        website_section = f"Website content (first 3000 chars):\n{website_content}"
    else:
        website_section = "No website provided."

    prompt = f"""You are a digital presence auditor for small businesses.

Business: {intake['business_name']}
Industry: {intake['industry']}
City: {intake['city']}, Indiana
{website_section}

Audit their digital presence and provide scores (1-10) and specific recommendations.

Return a structured markdown report with these exact sections:
## Website Score: X/10
(list 3 specific observations about their website or note they have no website)

## Social Media Presence
(assess likely gaps based on industry and location)

## Top 3 Digital Quick Wins
(specific, actionable steps they can take in the next 30 days)

## Digital Priority Score: X/10
(overall urgency of digital improvements needed)

Be specific and actionable. If no website, focus on what they're missing."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
