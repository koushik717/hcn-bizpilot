import anthropic

client = anthropic.Anthropic()

HCN_SERVICES = """
HCN Services:
1. Digital Presence & Website Development — Build or redesign websites, improve SEO, set up Google Business Profile
2. AI Solutions & Chatbots — Custom AI tools, chatbots for customer service, data analysis
3. Marketing Strategy — Social media strategy, content planning, email marketing setup
4. Business Planning — Strategic planning, grant writing support, pitch deck creation
5. Tech Workshops & Training — Staff training on AI tools, cybersecurity awareness, digital marketing
6. Economic Development Consulting — Connect with Indiana SBDC, ROI grants, rural development programs
"""

def run_hcn_matchmaker(intake: dict) -> str:
    """
    Agent 4: Match the business to specific HCN services.
    Returns a markdown string with service recommendations.
    """
    prompt = f"""You are an HCN (Heartland Community Network) services advisor.

HCN helps rural Indiana small businesses with technology and consulting.

{HCN_SERVICES}

Business Profile:
- Name: {intake['business_name']}
- Industry: {intake['industry']}
- Challenge: {intake['biggest_challenge']}
- Has website: {'Yes - ' + intake.get('website_url','') if intake.get('website_url') else 'No'}
- Team size: {intake['employee_count']}
- Revenue: {intake['monthly_revenue']}

Match this business to the most relevant HCN services and explain WHY each one fits their specific situation.

Return a structured markdown report with these exact sections:

## Recommended HCN Services (Priority Order)

### 1. [Service Name] — HIGHEST PRIORITY
Why this fits: (2 sentences specific to their situation)
Expected outcome: (specific result)

### 2. [Service Name]
Why this fits: (2 sentences)
Expected outcome: (specific result)

### 3. [Service Name]
Why this fits: (2 sentences)
Expected outcome: (specific result)

## Suggested First Step with HCN
(One specific action: which workshop to attend, which service to book first, etc.)

## Estimated Impact
(What could change for their business in 6 months with HCN support?)"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
