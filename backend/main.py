from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import BusinessIntake
from agents.market_analyst import run_market_analyst
from agents.digital_auditor import run_digital_auditor
from agents.strategy_advisor import run_strategy_advisor
from agents.hcn_matchmaker import run_hcn_matchmaker
from agents.synthesizer import run_synthesizer
from pdf_generator import generate_pdf
from email_sender import send_report
import asyncio
import concurrent.futures
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="HCN BizPilot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok", "service": "HCN BizPilot"}

@app.post("/analyze")
async def analyze_business(intake: BusinessIntake):
    """
    Main endpoint: runs 4 agents in parallel, synthesizes, generates PDF, sends email.
    """
    intake_dict = intake.model_dump()
    intake_dict['owner_email'] = str(intake_dict['owner_email'])

    # Run 4 agents in parallel using thread pool
    loop = asyncio.get_event_loop()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        market_future = loop.run_in_executor(executor, run_market_analyst, intake_dict)
        digital_future = loop.run_in_executor(executor, run_digital_auditor, intake_dict)
        strategy_future = loop.run_in_executor(executor, run_strategy_advisor, intake_dict)
        hcn_future = loop.run_in_executor(executor, run_hcn_matchmaker, intake_dict)

        # Wait for all 4 agents to complete
        market_analysis, digital_audit, strategy, hcn_match = await asyncio.gather(
            market_future, digital_future, strategy_future, hcn_future
        )

    # Run synthesizer after all agents complete
    executive_summary = run_synthesizer(
        intake_dict, market_analysis, digital_audit, strategy, hcn_match
    )

    # Generate PDF
    pdf_bytes = generate_pdf(
        intake_dict, executive_summary, market_analysis,
        digital_audit, strategy, hcn_match
    )

    # Send email
    try:
        send_report(intake_dict, pdf_bytes)
    except Exception as e:
        print(f"Email failed: {e}")
        # Don't fail the request if email fails

    return {
        "status": "success",
        "message": f"Report generated and sent to {intake_dict['owner_email']}",
        "sections": {
            "executive_summary": executive_summary,
            "market_analysis": market_analysis,
            "digital_audit": digital_audit,
            "strategy": strategy,
            "hcn_match": hcn_match
        }
    }
