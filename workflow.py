"""
LangGraph workflow orchestration for the lead generation pipeline.
"""

from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, END
from models import Company, CompanyResearch, Employee, OutreachEmail, LeadGenerationResult
from agents import CompanyResearcherAgent, EmployeeFinderAgent, EmailGeneratorAgent
from mock_data import get_all_companies
from config import Config
import operator


class WorkflowState(TypedDict):
    """State type for the workflow."""
    companies: List[Company]
    current_index: int
    research_results: Annotated[List[CompanyResearch], operator.add]
    employees_found: Annotated[List[List[Employee]], operator.add]
    outreach_emails: Annotated[List[OutreachEmail], operator.add]
    errors: Annotated[List[str], operator.add]


class LeadGenerationWorkflow:
    """
    Orchestrates the multi-agent lead generation workflow using LangGraph.
    """
    
    def __init__(self):
        """Initialize the workflow with agents."""
        self.company_researcher = CompanyResearcherAgent()
        self.employee_finder = EmployeeFinderAgent()
        self.email_generator = EmailGeneratorAgent()
        self.graph = self._build_graph()
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow."""
        # Create the graph
        workflow = StateGraph(WorkflowState)
        
        # Add nodes (processing steps)
        workflow.add_node("load_companies", self._load_companies)
        workflow.add_node("research_company", self._research_company)
        workflow.add_node("find_employees", self._find_employees)
        workflow.add_node("generate_email", self._generate_email)
        workflow.add_node("next_company", self._next_company)
        
        # Define edges (flow)
        workflow.set_entry_point("load_companies")
        workflow.add_edge("load_companies", "research_company")
        workflow.add_edge("research_company", "find_employees")
        workflow.add_edge("find_employees", "generate_email")
        workflow.add_edge("generate_email", "next_company")
        
        # Conditional edge: continue or end
        workflow.add_conditional_edges(
            "next_company",
            self._should_continue,
            {
                "continue": "research_company",
                "end": END
            }
        )
        
        return workflow.compile()
    
    def _load_companies(self, state: WorkflowState) -> WorkflowState:
        """Load companies to process."""
        print("\n" + "="*80)
        print("[LOADING COMPANIES FOR LEAD GENERATION")
        print("="*80)
        
        companies = get_all_companies()[:Config.MAX_COMPANIES]
        
        print(f"\n[OK] Loaded {len(companies)} companies for processing:")
        for i, company in enumerate(companies, 1):
            print(f"   {i}. {company.name} ({company.industry})")
        
        return {
            "companies": companies,
            "current_index": 0,
            "research_results": [],
            "employees_found": [],
            "outreach_emails": [],
            "errors": []
        }
    
    def _research_company(self, state: WorkflowState) -> WorkflowState:
        """Research the current company."""
        current_index = state["current_index"]
        company = state["companies"][current_index]
        
        print(f"\n{'='*80}")
        print(f"[RESEARCHING COMPANY {current_index + 1}/{len(state['companies'])}]")
        print(f"{'='*80}")
        print(f"Company: {company.name}")
        print(f"Industry: {company.industry}")
        print(f"Size: {company.size} ({company.employee_count} employees)")
        print(f"\nAnalyzing company profile and identifying opportunities...")
        
        try:
            research = self.company_researcher.research_company(company)
            
            print(f"\n[OK] Research Complete!")
            print(f"   Priority Score: {research.priority_score}/10")
            print(f"\n   Summary: {research.summary}")
            print(f"\n   Key Pain Points:")
            for pain_point in research.pain_points:
                print(f"   • {pain_point}")
            
            return {"research_results": [research]}
        
        except Exception as e:
            error_msg = f"Error researching {company.name}: {str(e)}"
            print(f"\n[ERROR] {error_msg}")
            return {"errors": [error_msg]}
    
    def _find_employees(self, state: WorkflowState) -> WorkflowState:
        """Find decision-makers at the current company."""
        current_index = state["current_index"]
        company = state["companies"][current_index]
        
        print(f"\n{'='*80}")
        print(f"[FINDING DECISION-MAKERS]")
        print(f"{'='*80}")
        print(f"Searching for relevant contacts at {company.name}...")
        
        try:
            employees = self.employee_finder.find_decision_makers(company)
            
            print(f"\n[OK] Found {len(employees)} decision-maker(s):")
            for emp in employees:
                print(f"   • {emp.name} - {emp.title}")
                print(f"     Email: {emp.email}")
            
            return {"employees_found": [employees]}
        
        except Exception as e:
            error_msg = f"Error finding employees for {company.name}: {str(e)}"
            print(f"\n[ERROR] {error_msg}")
            return {"errors": [error_msg]}
    
    def _generate_email(self, state: WorkflowState) -> WorkflowState:
        """Generate personalized outreach email."""
        current_index = state["current_index"]
        company = state["companies"][current_index]
        research = state["research_results"][current_index]
        employees = state["employees_found"][current_index]
        
        print(f"\n{'='*80}")
        print(f"[GENERATING PERSONALIZED OUTREACH EMAIL]")
        print(f"{'='*80}")
        
        try:
            # Select primary recipient
            primary_recipient = self.employee_finder.prioritize_recipients(employees)
            print(f"Primary recipient: {primary_recipient.name} ({primary_recipient.title})")
            
            print(f"\nCrafting personalized email...")
            email = self.email_generator.generate_outreach_email(
                company=company,
                employee=primary_recipient,
                research=research
            )
            
            print(f"\n[OK] Email Generated!")
            print(f"\n   Subject: {email.subject}")
            print(f"\n   Personalization Elements:")
            for element in email.personalization_elements:
                print(f"   • {element}")
            
            return {"outreach_emails": [email]}
        
        except Exception as e:
            error_msg = f"Error generating email for {company.name}: {str(e)}"
            print(f"\n[ERROR] {error_msg}")
            return {"errors": [error_msg]}
    
    def _next_company(self, state: WorkflowState) -> WorkflowState:
        """Move to the next company."""
        return {"current_index": state["current_index"] + 1}
    
    def _should_continue(self, state: WorkflowState) -> str:
        """Determine if we should process more companies."""
        if state["current_index"] < len(state["companies"]):
            return "continue"
        return "end"
    
    def run(self) -> LeadGenerationResult:
        """
        Execute the complete lead generation workflow.
        
        Returns:
            LeadGenerationResult with all generated data
        """
        print("\n" + "="*80)
        print(" STARTING AI-DRIVEN LEAD GENERATION WORKFLOW")
        print("="*80)
        
        # Initialize state
        initial_state: WorkflowState = {
            "companies": [],
            "current_index": 0,
            "research_results": [],
            "employees_found": [],
            "outreach_emails": [],
            "errors": []
        }
        
        # Run the workflow
        final_state = self.graph.invoke(initial_state)
        
        # Create result object
        result = LeadGenerationResult(
            total_companies_processed=len(final_state["companies"]),
            research_summaries=final_state["research_results"],
            outreach_emails=final_state["outreach_emails"],
            success=len(final_state["errors"]) == 0
        )
        
        print("\n" + "="*80)
        print("[OK] WORKFLOW COMPLETED SUCCESSFULLY")
        print("="*80)
        print(f"\nProcessed {result.total_companies_processed} companies")
        print(f"Generated {len(result.outreach_emails)} personalized emails")
        
        if final_state["errors"]:
            print(f"\n[WARNING] Encountered {len(final_state['errors'])} error(s)")
        
        return result


def run_workflow() -> LeadGenerationResult:
    workflow = LeadGenerationWorkflow()
    return workflow.run()


