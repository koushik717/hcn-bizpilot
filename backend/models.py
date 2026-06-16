from pydantic import BaseModel, EmailStr
from typing import Optional

class BusinessIntake(BaseModel):
    business_name: str
    business_description: str        # What does your business do?
    biggest_challenge: str           # What is your biggest challenge?
    website_url: Optional[str] = None
    employee_count: str              # "1-5", "6-20", "21-50", "50+"
    monthly_revenue: str             # "<$10k", "$10k-$50k", "$50k-$200k", "$200k+"
    owner_name: str
    owner_email: EmailStr
    city: str
    industry: str
