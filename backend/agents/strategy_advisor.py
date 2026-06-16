import anthropic

client = anthropic.Anthropic()

def run_strategy_advisor(intake: dict) -> str:
    """
    Agent 3: Generate a 3-step strategic action plan.
    Returns a markdown string with prioritized recommendations.
    """
    prompt = f"""You are a senior business strategist specializing in rural small businesses in Indiana.

Business Profile:
- Name: {intake['business_name']}
- Industry: {intake['industry']}
- Location: {intake['city']}, Indiana
- Description: {intake['business_description']}
- Biggest Challenge: {intake['biggest_challenge']}
- Team Size: {intake['employee_count']} employees
- Monthly Revenue: {intake['monthly_revenue']}

Create a focused 90-day strategic action plan. Be extremely specific to their situation.

Return a structured markdown report with these exact sections:

## Strategic Assessment
(2-3 sentences diagnosing their core situation)

## 90-Day Action Plan

### Step 1 (Days 1-30): [Title]
- What to do
- Why it matters
- Expected outcome

### Step 2 (Days 31-60): [Title]
- What to do
- Why it matters
- Expected outcome

### Step 3 (Days 61-90): [Title]
- What to do
- Why it matters
- Expected outcome

## Key Success Metric
(One specific, measurable goal they should hit in 90 days)

Be direct, specific, and avoid generic advice. Every recommendation must be tailored to their exact situation."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
