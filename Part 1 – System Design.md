## Part 1 – System Design

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    WORKFLOW ORCHESTRATOR                         │
│                     (LangGraph State Machine)                    │
└────────────────────────┬────────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┬────────────────┐
        │                │                │                │
        ▼                ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Company    │  │   Company    │  │   Employee   │  │    Email     │
│Identification│─>│  Researcher  │─>│    Finder    │─>│  Generator   │
│   (Mock DB)  │  │  (GPT-4o)    │  │  (Logic)     │  │  (GPT-4o)    │
└──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘
                                                               │
                                                               ▼
                                                      ┌────────────────┐
                                                      │ JSON Output +  │
                                                      │ CLI Display    │
                                                      └────────────────┘
```

### System Components

#### 1. **Company Identification Agent**
- **Purpose:** Load and filter target companies
- **Input:** Mock JSON database (`data/companies.json`)
- **Output:** List of 2-3 companies matching criteria
- **Technology:** Python file I/O, Pydantic models

#### 2. **Company Researcher Agent** (AI)
- **Purpose:** Analyze companies and identify opportunities
- **Input:** Company profile (industry, size, challenges)
- **Output:** Research summary, pain points, Lucidya fit, priority score (0-10)
- **Technology:** OpenAI GPT-4o-mini, LangChain
- **Key Feature:** AI evaluates lead quality and relevance

#### 3. **Employee Finder Agent**
- **Purpose:** Identify decision-makers (CMO, VP Marketing, CX leads)
- **Input:** Company ID
- **Output:** List of employees with titles, emails, LinkedIn profiles
- **Technology:** Mock employee database, priority ranking algorithm

#### 4. **Email Generator Agent** (AI)
- **Purpose:** Create personalized outreach emails
- **Input:** Company research + employee information
- **Output:** Personalized email with subject, body, specific use cases
- **Technology:** OpenAI GPT-4o-mini with prompt engineering
- **Key Feature:** more personalization elements per email

#### 5. **Workflow Orchestrator**
- **Purpose:** Manage multi-agent pipeline execution
- **Technology:** LangGraph (state machine framework)
- **Features:** State management, error handling, progress tracking

---

### Workflow: Company Discovery to Outreach

```
Step 1: Load Companies
   │
   ├─> Load from data/companies.json
   ├─> Filter by criteria (industry, size)
   └─> Select 2-3 target companies
   
Step 2: Research Each Company (AI)
   │
   ├─> Analyze: industry, challenges, tech stack
   ├─> Identify: pain points, urgent needs
   ├─> Map: Lucidya features to company needs
   ├─> Generate: use case examples
   └─> Score: priority rating (0-10)
   
Step 3: Find Decision-Makers
   │
   ├─> Query employee database by company_id
   ├─> Filter: C-level, VP-level, Director-level
   ├─> Prioritize: CMO > VP Marketing > Director
   └─> Return: top 2 contacts per company
   
Step 4: Generate Personalized Email (AI)
   │
   ├─> Input: research + employee + Lucidya features
   ├─> Personalize: greeting, pain points, use cases
   ├─> Include: specific ROI examples.
   ├─> Add: soft CTA (request brief chat)
   └─> Output: subject line + email body
   
Step 5: Output Results
   │
   ├─> Save to JSON (CRM-ready format)
   ├─> Display in CLI (formatted)

================================================================================
                    EXECUTION FLOW
================================================================================

main.py
  │
  ├──> workflow.py (LangGraph)
  │     │
  │     ├──> Load Companies (mock_data.py)
  │     │
  │     ├──> For each company:
  │     │     │
  │     │     ├──> CompanyResearcherAgent (AI analysis)
  │     │     │
  │     │     ├──> EmployeeFinderAgent (find decision-makers)
  │     │     │
  │     │     └──> EmailGeneratorAgent (personalized email)
  │     │
  │     └──> Return results
  │
  └──> Save to output/results_*.json