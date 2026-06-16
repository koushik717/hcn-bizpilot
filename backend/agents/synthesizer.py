import anthropic

client = anthropic.Anthropic()

def run_synthesizer(intake: dict, market_analysis: str, digital_audit: str,
                     strategy: str, hcn_match: str) -> str:
    """
    Final agent: Synthesize all 4 agent outputs into a cohesive executive summary.
    Returns markdown for the top section of the PDF report.
    """
    prompt = f"""You are writing the executive summary for a professional business consulting report.

The report is for: {intake['business_name']} ({intake['industry']}, {intake['city']} Indiana)
Owner: {intake['owner_name']}
Their biggest challenge: {intake['biggest_challenge']}

You have 4 analysis sections below. Write a compelling 1-page executive summary that:
1. Opens with a strong 2-sentence overview of the business situation
2. Highlights the single most important finding from each analysis
3. Ends with a clear call to action to work with HCN

--- MARKET ANALYSIS ---
{market_analysis[:500]}

--- DIGITAL AUDIT ---
{digital_audit[:500]}

--- STRATEGY ---
{strategy[:500]}

--- HCN MATCH ---
{hcn_match[:500]}

Write the executive summary in markdown. Be professional, warm, and encouraging.
Address the owner by name. Make them feel understood, not sold to.

## Executive Summary

(Your summary here — 200-250 words max)"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
