import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import os

def send_report(intake: dict, pdf_bytes: bytes):
    """Send the PDF report to the business owner and HCN staff."""

    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")
    hcn_email = os.getenv("HCN_EMAIL", "hr@heartlandnet.com")

    msg = MIMEMultipart()
    msg['From'] = smtp_user
    msg['To'] = intake['owner_email']
    msg['Cc'] = hcn_email
    msg['Subject'] = f"Your HCN Business Intelligence Report — {intake['business_name']}"

    body = f"""Dear {intake['owner_name']},

Thank you for connecting with Heartland Community Network!

Your personalized Business Intelligence Report for {intake['business_name']} is attached.
This report includes:
- Competitive market analysis
- Digital presence audit
- 90-day strategic action plan
- Recommended HCN services tailored to your business

Our team will follow up within 2 business days to discuss your report and next steps.

Best regards,
Heartland Community Network Team
heartlandnet.com
"""

    msg.attach(MIMEText(body, 'plain'))

    pdf_attachment = MIMEApplication(pdf_bytes, _subtype='pdf')
    pdf_attachment.add_header('Content-Disposition', 'attachment',
                               filename=f"HCN_Report_{intake['business_name'].replace(' ','_')}.pdf")
    msg.attach(pdf_attachment)

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)
