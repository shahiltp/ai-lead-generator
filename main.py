"""
Main CLI entry point for the Marketing Lead Generation system.
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from workflow import run_workflow
from config import Config


def save_results_to_json(result, output_path: Path):
    """Save results to JSON file."""
    output_data = {
        "timestamp": result.timestamp.isoformat(),
        "total_companies_processed": result.total_companies_processed,
        "success": result.success,
        "companies": []
    }
    
    # to Structure data by company
    for i, research in enumerate(result.research_summaries):
        company_data = {
            "company_info": {
                "id": research.company.id,
                "name": research.company.name,
                "industry": research.company.industry,
                "size": research.company.size,
                "website": research.company.website,
                "location": research.company.location,
                "employee_count": research.company.employee_count,
                "revenue_range": research.company.revenue_range
            },
            "research": {
                "summary": research.summary,
                "pain_points": research.pain_points,
                "lucidya_fit": research.lucidya_fit,
                "relevant_features": research.relevant_features,
                "use_case_examples": research.use_case_examples,
                "priority_score": research.priority_score
            },
            "outreach_email": None
        }
        
        # Find corresponding email
        if i < len(result.outreach_emails):
            email = result.outreach_emails[i]
            company_data["outreach_email"] = {
                "recipient": {
                    "name": email.recipient.name,
                    "title": email.recipient.title,
                    "email": email.recipient.email
                },
                "subject": email.subject,
                "body": email.body,
                "personalization_elements": email.personalization_elements,
                "generated_at": email.generated_at.isoformat()
            }
        
        output_data["companies"].append(company_data)
    
    # Save to file
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)


def display_results_summary(result):
    """Display a formatted summary of results."""
    print("\n" + "="*80)
    print("[RESULTS SUMMARY]")
    print("="*80)
    
    for i, research in enumerate(result.research_summaries):
        print(f"\n{'='*80}")
        print(f"COMPANY {i+1}: {research.company.name}")
        print(f"{'='*80}")
        
        print(f"\n[Company Profile]:")
        print(f"   Industry: {research.company.industry}")
        print(f"   Size: {research.company.size} ({research.company.employee_count} employees)")
        print(f"   Location: {research.company.location}")
        print(f"   Website: {research.company.website}")
        
        print(f"\n[Priority Score]: {research.priority_score}/10")
        
        print(f"\n[Summary]:")
        print(f"   {research.summary}")
        
        print(f"\n[Pain Points]:")
        for point in research.pain_points:
            print(f"   • {point}")
        
        print(f"\n[How Lucidya Can Help]:")
        print(f"   {research.lucidya_fit}")
        
        print(f"\n[Use Case Examples]:")
        for example in research.use_case_examples:
            print(f"   • {example}")
        
        # Display email
        if i < len(result.outreach_emails):
            email = result.outreach_emails[i]
            print(f"\n[Outreach Email]:")
            print(f"   To: {email.recipient.name} ({email.recipient.title})")
            print(f"   Email: {email.recipient.email}")
            print(f"\n   Subject: {email.subject}")
            print(f"\n   Body:")
            print("   " + "\n   ".join(email.body.split("\n")))


def main():
    """Main execution function."""
    print("""
================================================================================
                                                                              
            AI-DRIVEN MARKETING LEAD GENERATION SYSTEM                        
                        Powered by Lucidya                                    
                                                                              
================================================================================
""")
    
    try:
        # Validate configuration
        Config.validate()
        print(f"[OK] Configuration validated")
        print(f"   Model: {Config.OPENAI_MODEL}")
        print(f"   Maximum Companies i will process: {Config.MAX_COMPANIES}")
        
    except ValueError as e:
        print(f"\n[ERROR] Configuration Error: {e}")
        print("\nPlease create a .env file with your OPENAI_API_KEY.")
        print("See .env.example for reference.")
        sys.exit(1)
    
    try:
        # Run the workflow
        result = run_workflow()
        
        # Display results
        display_results_summary(result)
        
        # Save to JSON
        output_path = Config.OUTPUT_DIR / f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        save_results_to_json(result, output_path)
        
        print(f"\n{'='*80}")
        print(f"Results saved to: {output_path}")
        print(f"{'='*80}\n")
        
    except Exception as e:
        print(f"\n[ERROR]: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()


