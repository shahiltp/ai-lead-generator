"""
Data models for the Marketing Lead Generation system.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, EmailStr


class Company(BaseModel):
    """Model representing a target company."""
    
    id: str
    name: str
    industry: str
    size: str = Field(description="Company size: Small, Medium, Large, or Enterprise")
    website: str
    location: str
    description: str
    challenges: List[str] = Field(default_factory=list)
    tech_stack: List[str] = Field(default_factory=list)
    revenue_range: Optional[str] = None
    employee_count: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "company_001",
                "name": "TechCorp Inc",
                "industry": "Technology",
                "size": "Medium",
                "website": "https://techcorp.com",
                "location": "San Francisco, CA",
                "description": "Leading SaaS provider",
                "challenges": ["Customer retention", "Support quality"],
                "tech_stack": ["Salesforce", "Zendesk"],
                "revenue_range": "$10M-$50M",
                "employee_count": 250
            }
        }


class Employee(BaseModel):
    """Model representing a company employee (decision-maker)."""
    
    id: str
    name: str
    title: str
    department: str
    email: EmailStr
    company_id: str
    decision_maker: bool = True
    linkedin_url: Optional[str] = None
    
    # class Config:
    #     json_schema_extra = {
    #         "example": {
    #             "id": "emp_001",
    #             "name": "Jane Smith",
    #             "title": "VP of Marketing",
    #             "department": "Marketing",
    #             "email": "jane.smith@techcorp.com",
    #             "company_id": "company_001",
    #             "decision_maker": True,
    #             "linkedin_url": "https://linkedin.com/in/janesmith"
    #         }
    #     }


class CompanyResearch(BaseModel):
    """Model for detailed company research results."""
    
    company: Company
    summary: str = Field(description="Comprehensive company summary")
    pain_points: List[str] = Field(description="Identified business challenges currently")
    lucidya_fit: str = Field(description="How Lucidya can help this company")
    relevant_features: List[str] = Field(description="Most relevant Lucidya features")
    use_case_examples: List[str] = Field(description="Specific use case examples")
    priority_score: float = Field(ge=0, le=10, description="Lead quality score (0-10)")
    
    # class Config:
    #     json_schema_extra = {
    #         "example": {
    #             "company": {},
    #             "summary": "TechCorp is a rapidly growing SaaS company...",
    #             "pain_points": ["Customer churn", "Support bottlenecks"],
    #             "lucidya_fit": "Lucidya can help by providing real-time analytics...",
    #             "relevant_features": ["Conversation analytics", "Sentiment analysis"],
    #             "use_case_examples": ["Reduce support ticket resolution time by 40%"],
    #             "priority_score": 8.5
    #         }
    #     }


class OutreachEmail(BaseModel):
    """Model for generated outreach email."""
    
    subject: str
    body: str
    recipient: Employee
    company: Company
    generated_at: datetime = Field(default_factory=datetime.now)
    personalization_elements: List[str] = Field(
        default_factory=list,
        description="Key personalization points used"
    )
    
    # class Config:
    #     json_schema_extra = {
    #         "example": {
    #             "subject": "Helping TechCorp improve customer insights",
    #             "body": "Dear Jane,\n\nI noticed TechCorp...",
    #             "recipient": {},
    #             "company": {},
    #             "generated_at": "2025-10-09T10:00:00",
    #             "personalization_elements": [
    #                 "Referenced company size",
    #                 "Mentioned specific challenge"
    #             ]
    #         }
    #     }


class WorkflowState(BaseModel):
    """State model for LangGraph workflow."""
    
    companies: List[Company] = Field(default_factory=list)
    current_company_index: int = 0
    research_results: List[CompanyResearch] = Field(default_factory=list)
    employees: List[Employee] = Field(default_factory=list)
    outreach_emails: List[OutreachEmail] = Field(default_factory=list)
    status: str = "initialized"
    error_message: Optional[str] = None
    
    class Config:
        arbitrary_types_allowed = True


class LeadGenerationResult(BaseModel):
    """Final output model containing all results."""
    
    timestamp: datetime = Field(default_factory=datetime.now)
    total_companies_processed: int
    research_summaries: List[CompanyResearch]
    outreach_emails: List[OutreachEmail]
    success: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "timestamp": "2025-10-09T10:00:00",
                "total_companies_processed": 3,
                "research_summaries": [],
                "outreach_emails": [],
                "success": True
            }
        }


