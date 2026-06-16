from weasyprint import HTML
import base64
from datetime import datetime
import re


def generate_pdf(intake: dict, executive_summary: str, market_analysis: str,
                  digital_audit: str, strategy: str, hcn_match: str) -> bytes:
    """Generate a branded PDF report using WeasyPrint."""

    html_content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  body {{
    font-family: 'Georgia', serif;
    color: #1a1a2e;
    margin: 0;
    padding: 0;
    font-size: 11pt;
    line-height: 1.6;
  }}
  .cover {{
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    color: white;
    padding: 60px 50px;
    min-height: 200px;
  }}
  .cover h1 {{
    font-size: 28pt;
    margin: 0 0 10px 0;
    font-weight: bold;
  }}
  .cover h2 {{
    font-size: 16pt;
    margin: 0 0 5px 0;
    font-weight: normal;
    opacity: 0.9;
  }}
  .cover .subtitle {{
    font-size: 11pt;
    opacity: 0.7;
    margin-top: 20px;
  }}
  .hcn-badge {{
    background: rgba(255,255,255,0.15);
    display: inline-block;
    padding: 8px 20px;
    border-radius: 20px;
    font-size: 10pt;
    margin-top: 15px;
  }}
  .content {{
    padding: 40px 50px;
  }}
  h2 {{
    color: #0f3460;
    border-bottom: 2px solid #0f3460;
    padding-bottom: 5px;
    margin-top: 30px;
    font-size: 14pt;
  }}
  h3 {{
    color: #16213e;
    font-size: 12pt;
    margin-top: 20px;
  }}
  .section {{
    margin-bottom: 30px;
    page-break-inside: avoid;
  }}
  .exec-summary {{
    background: #f8f9ff;
    border-left: 4px solid #0f3460;
    padding: 20px 25px;
    border-radius: 0 8px 8px 0;
    margin-bottom: 30px;
  }}
  .footer {{
    background: #1a1a2e;
    color: white;
    padding: 20px 50px;
    font-size: 9pt;
    text-align: center;
    opacity: 0.9;
  }}
  ul {{ padding-left: 20px; }}
  li {{ margin-bottom: 5px; }}
  p {{ margin: 8px 0; }}
  @page {{
    margin: 0;
    size: A4;
  }}
</style>
</head>
<body>

<div class="cover">
  <h1>Business Intelligence Report</h1>
  <h2>{intake['business_name']}</h2>
  <p style="opacity:0.8; margin:5px 0">{intake['industry']} · {intake['city']}, Indiana</p>
  <p style="opacity:0.8; margin:5px 0">Prepared for: {intake['owner_name']}</p>
  <div class="hcn-badge">Powered by Heartland Community Network + Claude AI</div>
  <p class="subtitle">Generated: {datetime.now().strftime('%B %d, %Y')}</p>
</div>

<div class="content">

  <div class="exec-summary">
    {_md_to_html(executive_summary)}
  </div>

  <div class="section">
    {_md_to_html(market_analysis)}
  </div>

  <div class="section">
    {_md_to_html(digital_audit)}
  </div>

  <div class="section">
    {_md_to_html(strategy)}
  </div>

  <div class="section">
    {_md_to_html(hcn_match)}
  </div>

</div>

<div class="footer">
  <p>Heartland Community Network | heartlandnet.com | hr@heartlandnet.com</p>
  <p>This report was generated using AI analysis. HCN consultants are available to discuss findings.</p>
</div>

</body>
</html>
"""

    pdf_bytes = HTML(string=html_content).write_pdf()
    return pdf_bytes


def _md_to_html(md_text: str) -> str:
    """Simple markdown to HTML converter for the PDF."""
    html = md_text
    # Headers
    html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    # Bold
    html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
    # Bullet points
    html = re.sub(r'^- (.+)$', r'<li>\1</li>', html, flags=re.MULTILINE)
    html = re.sub(r'(<li>.*</li>)', r'<ul>\1</ul>', html, flags=re.DOTALL)
    # Paragraphs
    html = re.sub(r'\n\n', r'</p><p>', html)
    html = f'<p>{html}</p>'
    return html
