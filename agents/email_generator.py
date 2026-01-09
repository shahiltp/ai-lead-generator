"""
Email Generator Agent - Creates personalized outreach emails.
"""

from datetime import datetime
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from models import Company, Employee, CompanyResearch, OutreachEmail
from config import Config
import json


class EmailGeneratorAgent:
    """
    Agent responsible for generating personalized outreach emails.
    """
    
    def __init__(self):
        """Initialize the Email Generator Agent with LLM."""
        self.llm = ChatOpenAI(
            model=Config.OPENAI_MODEL,
            temperature=0.8,  # Higher temperature for creative email writing
            api_key=Config.OPENAI_API_KEY
        )
    
    def generate_outreach_email(
        self,
        company: Company,
        employee: Employee,
        research: CompanyResearch
    ) -> OutreachEmail:
        """
        Generate a personalized outreach email.
        
        Args:
            company: Target company
            employee: Recipient employee
            research: Company research results
            
        Returns:
            OutreachEmail object with subject and body
        """
        system_prompt = f"""You are an expert B2B sales email writer for {Config.COMPANY_NAME}.

Your goal is to write compelling, personalized outreach emails that:
1. Are conversational and authentic (not salesy)
2. Show genuine understanding of the recipient's challenges
3. Provide value upfront
4. Include specific, relevant use cases
5. Have a clear but soft call-to-action
6. Are concise (under 200 words)

Guidelines:
- Address the recipient by first name
- Reference specific company challenges
- Avoid generic statements
- Use "we" language to build partnership
- Include social proof when relevant
- End with a question or easy next step

{Config.COMPANY_NAME} Info:
{Config.PRODUCT_DESCRIPTION}

Write in a professional yet approachable tone suitable for Middle East business culture."""

        human_prompt = f"""Create a personalized outreach email for:

Recipient: {employee.name}
Title: {employee.title}
Company: {company.name}
Industry: {company.industry}

Company Research:
Summary: {research.summary}

Key Pain Points:
{chr(10).join('- ' + point for point in research.pain_points)}

How We Can Help:
{research.lucidya_fit}

Relevant Features:
{chr(10).join('- ' + feature for feature in research.relevant_features)}

Use Case Examples:
{chr(10).join('- ' + example for example in research.use_case_examples)}

Generate the email in the following JSON format:
{{
    "subject": "compelling subject line (under 60 characters)",
    "body": "full email body with greeting, content, and signature",
    "personalization_elements": ["element 1", "element 2", "element 3"]
}}

The email signature should be:
Best regards,
[Your Name]
{Config.COMPANY_NAME}
{Config.COMPANY_WEBSITE}

Respond ONLY with valid JSON, no additional text."""

        try:
            response = self.llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ])
            
            # Parse JSON response
            result = json.loads(response.content)
            
            # Create OutreachEmail object
            email = OutreachEmail(
                subject=result["subject"],
                body=result["body"],
                recipient=employee,
                company=company,
                generated_at=datetime.now(),
                personalization_elements=result.get("personalization_elements", [])
            )
            
            return email
            
        except json.JSONDecodeError as e:
            print(f"Warning: JSON parsing failed for email generation. Using fallback.")
            return self._create_fallback_email(company, employee, research)
        except Exception as e:
            print(f"Error generating email for {company.name}: {str(e)}")
            return self._create_fallback_email(company, employee, research)
    
    def _create_fallback_email(
        self,
        company: Company,
        employee: Employee,
        research: CompanyResearch
    ) -> OutreachEmail:
        """Create a basic email as fallback."""
        first_name = employee.name.split()[0]
        
        subject = f"Helping {company.name} improve customer insights"
        
        body = f"""Dear {first_name},

I hope this message finds you well. I came across {company.name} and was impressed by your work in the {company.industry} space.

I noticed that {research.pain_points[0].lower() if research.pain_points else 'understanding customer feedback'} could be a challenge. At {Config.COMPANY_NAME}, we help companies like yours leverage AI-powered analytics to gain deeper customer insights.

{research.use_case_examples[0] if research.use_case_examples else 'Our clients typically see significant improvements in customer satisfaction.'}

Would you be open to a brief conversation about how we might help {company.name}?

Best regards,
[Your Name]
{Config.COMPANY_NAME}
{Config.COMPANY_WEBSITE}"""

        return OutreachEmail(
            subject=subject,
            body=body,
            recipient=employee,
            company=company,
            generated_at=datetime.now(),
            personalization_elements=[
                "Company name",
                "Industry reference",
                "Specific pain point"
            ]
        )


