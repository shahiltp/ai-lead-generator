"""
Streamlit UI for the Marketing Lead Generation system.
Optional web interface for interactive lead generation.
"""

import streamlit as st
import json
from datetime import datetime
from pathlib import Path
from workflow import LeadGenerationWorkflow
from config import Config
from mock_data import get_all_companies

# Page configuration
st.set_page_config(
    page_title="AI Lead Generation - Lucidya",
    
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .company-card {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        background-color: #f9f9f9;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
    .email-preview {
        background-color: #ffffff;
        border: 1px solid #ddd;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)


def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<h1 class="main-header">AI Lead Generation System</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p style="text-align: center; font-size: 1.2rem; color: #666;">'
        'Powered by <strong>Lucidya</strong> | AI-Driven Marketing Intelligence'
        '</p>',
        unsafe_allow_html=True
    )
    
    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/300x100/667eea/ffffff?text=Lucidya", use_container_width=True)
        st.markdown("---")
        
        st.header("⚙️ Configuration")
        
        # Check API key
        if Config.OPENAI_API_KEY:
            st.success("✅ OpenAI API Key Configured")
        else:
            st.error("❌ OpenAI API Key Missing")
            st.info("Please add your API key to the .env file")
            return
        
        st.metric("Model", Config.OPENAI_MODEL)
        st.metric("Max Companies", Config.MAX_COMPANIES)
        
        st.markdown("---")
        
        st.header("📊 About")
        st.markdown("""
        This system automates:
        - Company research
        - Decision-maker discovery
        - Personalized email generation
        
        **Tech Stack:**
        - LangChain
        - LangGraph
        - GPT-4o-mini
        """)
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["🚀 Generate Leads", "📋 View Companies", "📈 Analytics"])
    
    with tab1:
        st.header("Generate Personalized Outreach")
        st.markdown("Click the button below to run the AI-driven lead generation workflow.")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Run Lead Generation", type="primary", use_container_width=True):
                run_lead_generation()
    
    with tab2:
        st.header("Target Companies")
        display_companies()
    
    with tab3:
        st.header("Analytics Dashboard")
        display_analytics()


def run_lead_generation():
    """Run the lead generation workflow with progress tracking."""
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        status_text.text("🔄 Initializing workflow...")
        progress_bar.progress(10)
        
        # Initialize workflow
        workflow = LeadGenerationWorkflow()
        
        status_text.text("🔍 Loading companies...")
        progress_bar.progress(20)
        
        # Run workflow (this will take time)
        with st.spinner("AI agents are working..."):
            result = workflow.run()
        
        progress_bar.progress(90)
        status_text.text("💾 Saving results...")
        
        # Save results
        output_path = Config.OUTPUT_DIR / f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        save_results(result, output_path)
        
        progress_bar.progress(100)
        status_text.text("✅ Complete!")
        
        # Display results
        st.success(f"✅ Successfully processed {result.total_companies_processed} companies!")
        
        display_results(result)
        
        st.download_button(
            label="📥 Download Results (JSON)",
            data=open(output_path, 'r', encoding='utf-8').read(),
            file_name=f"lead_generation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
        
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        import traceback
        st.code(traceback.format_exc())


def display_results(result):
    """Display the lead generation results."""
    
    st.markdown("---")
    st.header("📊 Results")
    
    # Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Companies Processed", result.total_companies_processed)
    with col2:
        st.metric("Emails Generated", len(result.outreach_emails))
    with col3:
        avg_score = sum(r.priority_score for r in result.research_summaries) / len(result.research_summaries)
        st.metric("Avg Priority Score", f"{avg_score:.1f}/10")
    
    st.markdown("---")
    
    # Display each company's results
    for i, research in enumerate(result.research_summaries):
        with st.expander(f"📊 {research.company.name} - Score: {research.priority_score}/10", expanded=True):
            
            # Company info
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("Company Profile")
                st.write(f"**Industry:** {research.company.industry}")
                st.write(f"**Size:** {research.company.size} ({research.company.employee_count} employees)")
                st.write(f"**Location:** {research.company.location}")
                st.write(f"**Website:** [{research.company.website}]({research.company.website})")
                
                st.markdown("**Summary:**")
                st.info(research.summary)
            
            with col2:
                st.subheader("Priority Score")
                st.metric("Lead Quality", f"{research.priority_score}/10")
                
                # Score visualization
                progress_percent = research.priority_score / 10
                if research.priority_score >= 8:
                    color = "green"
                    label = "High Priority"
                elif research.priority_score >= 6:
                    color = "orange"
                    label = "Medium Priority"
                else:
                    color = "red"
                    label = "Low Priority"
                
                st.markdown(f"**Status:** :{color}[{label}]")
            
            # Pain points
            st.subheader("⚠️ Pain Points")
            for point in research.pain_points:
                st.markdown(f"- {point}")
            
            # Lucidya fit
            st.subheader("💡 How Lucidya Can Help")
            st.success(research.lucidya_fit)
            
            # Use cases
            st.subheader("✨ Use Case Examples")
            for example in research.use_case_examples:
                st.markdown(f"- {example}")
            
            # Email
            if i < len(result.outreach_emails):
                email = result.outreach_emails[i]
                st.subheader("✉️ Generated Outreach Email")
                
                st.markdown('<div class="email-preview">', unsafe_allow_html=True)
                
                st.markdown(f"**To:** {email.recipient.name} ({email.recipient.title})")
                st.markdown(f"**Email:** {email.recipient.email}")
                st.markdown(f"**Subject:** {email.subject}")
                
                st.markdown("---")
                
                st.markdown("**Body:**")
                st.text_area(
                    "Email Body",
                    value=email.body,
                    height=300,
                    label_visibility="collapsed",
                    key=f"email_{i}"
                )
                
                st.markdown("**Personalization Elements:**")
                for element in email.personalization_elements:
                    st.markdown(f"- {element}")
                
                st.markdown('</div>', unsafe_allow_html=True)


def display_companies():
    """Display the list of target companies."""
    
    companies = get_all_companies()
    
    st.markdown(f"**Total Companies in Database:** {len(companies)}")
    
    for company in companies:
        with st.expander(f"🏢 {company.name}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Industry:** {company.industry}")
                st.write(f"**Size:** {company.size}")
                st.write(f"**Employees:** {company.employee_count}")
                st.write(f"**Revenue:** {company.revenue_range}")
                st.write(f"**Location:** {company.location}")
                st.write(f"**Website:** [{company.website}]({company.website})")
            
            with col2:
                st.write("**Tech Stack:**")
                for tech in company.tech_stack:
                    st.markdown(f"- {tech}")
            
            st.write("**Description:**")
            st.info(company.description)
            
            st.write("**Challenges:**")
            for challenge in company.challenges:
                st.markdown(f"- {challenge}")


def display_analytics():
    """Display analytics from previous runs."""
    
    output_dir = Config.OUTPUT_DIR
    
    if not output_dir.exists():
        st.info("No previous results found. Run lead generation first.")
        return
    
    json_files = list(output_dir.glob("*.json"))
    
    if not json_files:
        st.info("No previous results found. Run lead generation first.")
        return
    
    st.markdown(f"**Total Runs:** {len(json_files)}")
    
    # Display recent runs
    st.subheader("Recent Runs")
    
    for json_file in sorted(json_files, reverse=True)[:5]:
        with st.expander(f"📄 {json_file.name}"):
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Companies", data.get("total_companies_processed", 0))
            with col2:
                st.metric("Timestamp", data.get("timestamp", "N/A")[:10])
            with col3:
                status = "✅ Success" if data.get("success") else "❌ Failed"
                st.write(f"**Status:** {status}")
            
            if st.button(f"View Details", key=json_file.name):
                st.json(data)


def save_results(result, output_path: Path):
    """Save results to JSON file."""
    output_data = {
        "timestamp": result.timestamp.isoformat(),
        "total_companies_processed": result.total_companies_processed,
        "success": result.success,
        "companies": []
    }
    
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
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()


