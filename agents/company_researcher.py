"""
Company Researcher Agent - Gather and analyzes company information. mockdata is used for the prototype. we can add tool for websearch if needed.
"""

from typing import Dict
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from models import Company, CompanyResearch
from config import Config
import json


class CompanyResearcherAgent:
    """
    Agent responsible for researching companies and generating detailed summaries.
    """
    
    def __init__(self):
        """Initialize the Company Researcher Agent with LLM."""
        self.llm = ChatOpenAI(
            model=Config.OPENAI_MODEL,
            temperature=0.7,
            api_key=Config.OPENAI_API_KEY
        )
        
    def research_company(self, company: Company) -> CompanyResearch:
        """
        Conduct comprehensive research on a company.
        
        Args:
            company: Company object to research
            
        Returns:
            CompanyResearch object with detailed analysis
        """
        system_prompt = f"""You are an expert business analyst specializing in identifying 
how {Config.COMPANY_NAME}'s solutions can help companies improve their customer intelligence 
and analytics capabilities.

{Config.COMPANY_NAME} offers:
{Config.PRODUCT_DESCRIPTION}

Key Features:
{chr(10).join('- ' + feature for feature in Config.KEY_FEATURES)}

Your task is to analyze the given company and provide:
1. A comprehensive business summary
2. Key pain points related to customer intelligence and analytics
3. How {Config.COMPANY_NAME} can specifically help this company
4. Most relevant features for this company
5. Specific use case examples
6. A priority score (0-10) indicating lead quality

Be specific, insightful, and focus on actionable intelligence."""

        human_prompt = f"""Analyze this company:

Company Name: {company.name}
Industry: {company.industry}
Size: {company.size} ({company.employee_count} employees)
Revenue: {company.revenue_range}
Location: {company.location}
Description: {company.description}

Known Challenges:
{chr(10).join('- ' + challenge for challenge in company.challenges)}

Current Tech Stack:
{chr(10).join('- ' + tech for tech in company.tech_stack)}

Provide a detailed analysis in the following JSON format:
{{
    "summary": "comprehensive company summary (2-3 sentences)",
    "pain_points": ["pain point 1", "pain point 2", "pain point 3"],
    "lucidya_fit": "detailed explanation of how Lucidya can help (3-4 sentences)",
    "relevant_features": ["feature 1", "feature 2", "feature 3"],
    "use_case_examples": ["specific use case 1", "specific use case 2"],
    "priority_score": 8.5
}}

Respond ONLY with valid JSON, no additional text."""

        try:
            response = self.llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ])
            
            # Parse JSON response
            result = json.loads(response.content)
            
            # Create CompanyResearch object
            research = CompanyResearch(
                company=company,
                summary=result["summary"],
                pain_points=result["pain_points"],
                lucidya_fit=result["lucidya_fit"],
                relevant_features=result["relevant_features"],
                use_case_examples=result["use_case_examples"],
                priority_score=result["priority_score"]
            )
            
            return research
            
        except json.JSONDecodeError as e:
            # Fallback if JSON parsing fails
            print(f"Warning: JSON parsing failed for {company.name}. Using fallback.")
            return self._create_fallback_research(company)
        except Exception as e:
            print(f"Error researching company {company.name}: {str(e)}")
            return self._create_fallback_research(company)
    
    def _create_fallback_research(self, company: Company) -> CompanyResearch:
        """Create a basic research result as fallback."""
        return CompanyResearch(
            company=company,
            summary=f"{company.name} is a {company.size.lower()} company in the {company.industry} industry.",
            pain_points=company.challenges[:3] if company.challenges else ["Customer feedback management"],
            lucidya_fit=(
                f"Lucidya's AI-powered analytics can help {company.name} better understand "
                "their customers through advanced sentiment analysis and real-time monitoring."
            ),
            relevant_features=Config.KEY_FEATURES[:3],
            use_case_examples=[
                f"Improve customer satisfaction by analyzing feedback across all channels",
                f"Reduce response time to customer issues through real-time monitoring"
            ],
            priority_score=7.0
        )


