# AI-Powered Lead Generation System

An intelligent multi-agent system that automates company research, decision-maker discovery, and personalized outreach email generation using AI.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)](https://www.langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange.svg)](https://openai.com/)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Example Output](#example-output)
- [Tech Stack](#tech-stack)
- [Development](#development)
- [Troubleshooting](#troubleshooting)
- [Security & Privacy](#security--privacy)
- [Documentation](#documentation)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

This system demonstrates a complete AI-driven sales automation workflow that streamlines the process of identifying potential customers, understanding their needs, and creating personalized outreach communications.

The workflow consists of five main steps:

1. **Company Identification** - Identifies target companies from a database that could benefit from your product or service
2. **Company Research** - Uses AI to analyze companies, their industries, and identify pain points and opportunities
3. **Decision-Maker Discovery** - Finds relevant contacts such as CMOs, VPs, and Directors who make purchasing decisions
4. **Email Generation** - Creates highly personalized outreach emails with specific use cases tailored to each company
5. **Data Export** - Exports structured JSON data that's ready for CRM integration

The system is built with LangGraph for multi-agent orchestration and OpenAI GPT-4o-mini for intelligent analysis and content generation. It's designed to be modular, extensible, and production-ready.

---

## Features

### Core Capabilities

The system provides several key capabilities that work together to automate the lead generation process:

- **AI-Powered Company Research** - Performs deep analysis of companies, their industries, and identifies specific pain points that your solution can address
- **Intelligent Lead Scoring** - Assigns a priority rating (0-10) to each lead based on fit, opportunity, and relevance
- **Decision-Maker Discovery** - Automatically finds and prioritizes relevant contacts within target companies
- **Personalized Email Generation** - Creates context-aware, highly customized outreach emails that reference specific company challenges and use cases
- **Multi-Agent Architecture** - Uses LangGraph to orchestrate a workflow where specialized agents handle different aspects of the process
- **Structured Data Export** - Outputs JSON data in a format that's ready for integration with CRM systems like Salesforce or HubSpot
- **Multiple Interfaces** - Provides both a command-line interface for automation and a Streamlit web interface for interactive use

### Technical Highlights

From a technical perspective, the system includes:

- **State Machine Workflow** - Robust error handling and progress tracking throughout the pipeline
- **Type-Safe Data Models** - Uses Pydantic for data validation and type safety
- **Modular Design** - Easy to extend with new agents or integrate with different data sources
- **Production-Ready** - Comprehensive error handling, logging, and configuration management

---

## Architecture

The system uses a multi-agent architecture orchestrated with LangGraph, where each agent specializes in a specific task:

```
┌─────────────────────────────────────────────────────────┐
│           LangGraph Workflow Orchestrator                │
│              (State Machine)                             │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────┬────────────┐
        │            │            │            │
        ▼            ▼            ▼            ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   Company    │ │   Company    │ │   Employee   │ │    Email     │
│Identification│→│  Researcher   │→│    Finder    │→│  Generator   │
│  (Mock DB)   │ │  (GPT-4o)    │ │  (Logic)     │ │  (GPT-4o)    │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
                                                           │
                                                           ▼
                                                  ┌────────────────┐
                                                  │ JSON Output +  │
                                                  │ CLI Display    │
                                                  └────────────────┘
```

### System Components

The workflow consists of five main components:

1. **Company Identification Agent** - Loads and filters target companies from the database based on criteria like industry and company size
2. **Company Researcher Agent** - Uses AI to analyze companies, identify pain points, assess fit with your solution, and generate priority scores
3. **Employee Finder Agent** - Identifies decision-makers within target companies and prioritizes them based on role and relevance
4. **Email Generator Agent** - Creates personalized outreach emails that incorporate company-specific research, pain points, and use cases
5. **Workflow Orchestrator** - Manages the execution of the multi-agent pipeline, handles state transitions, and coordinates error handling

---

## Quick Start

### Prerequisites

Before you begin, make sure you have:

- Python 3.10 or higher installed
- An OpenAI API key (you can get one from [OpenAI's platform](https://platform.openai.com/api-keys))

### Installation

Follow these steps to get the system up and running:

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd MarketingLeadAgent
   ```

2. **Create a virtual environment** (highly recommended):
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   
   Create a `.env` file in the project root with the following content:
   ```bash
   # .env
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   MAX_COMPANIES=3
   OUTPUT_DIR=output
   ```

   **Important**: Never commit your `.env` file to version control. It contains sensitive information like your API keys.

---

## Usage

### Command-Line Interface

The simplest way to use the system is through the command-line interface:

```bash
python main.py
```

When you run this command, the system will:

1. Load target companies from the database
2. Research each company using AI to identify pain points and opportunities
3. Find decision-makers at each company
4. Generate personalized outreach emails for each contact
5. Display the results in a formatted way in your terminal
6. Save all results to a timestamped JSON file in the `output/` directory

The output file will be named something like `output/results_20251017_062337.json` and contains all the research, contact information, and generated emails in a structured format.

### Web Interface

If you prefer a visual interface, you can use the Streamlit web application:

```bash
streamlit run app.py
```

This will start a local web server, and you can access the interface by opening your browser to `http://localhost:8501`. The web interface provides:

- Interactive lead generation with progress tracking
- Visual display of company research and priority scores
- Email preview and editing capabilities
- Analytics dashboard showing previous runs
- Download functionality for generated results

---

## Project Structure

Here's how the project is organized:

```
MarketingLeadAgent/
├── .env                      # Environment variables (create this)
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── Part 1 – System Design.md  # Detailed architecture document
│
├── config.py                # Configuration loader
├── models.py                # Pydantic data models
├── mock_data.py             # Mock company/employee database
├── workflow.py              # LangGraph orchestration
├── main.py                  # CLI entry point
├── app.py                   # Streamlit UI
│
├── agents/
│   ├── __init__.py
│   ├── company_researcher.py   # AI company research agent
│   ├── employee_finder.py      # Decision-maker discovery agent
│   └── email_generator.py      # Email generation agent
│
├── data/
│   ├── companies.json          # Company database
│   ├── employees.json          # Employee database
│   └── README.md
│
└── output/
    └── results_*.json          # Generated results (JSON format)
```

---

## Configuration

You can customize the system's behavior by editing the `.env` file. Here are the available configuration options:

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | - | Yes |
| `OPENAI_MODEL` | LLM model to use | `gpt-4o-mini` | No |
| `MAX_COMPANIES` | Number of companies to process per run | `3` | No |
| `OUTPUT_DIR` | Directory where results are saved | `output` | No |

The `MAX_COMPANIES` setting is particularly useful for controlling costs during testing, as each company requires API calls for research and email generation.

---

## Example Output

### Company Research Summary

Here's an example of what the system generates for a company:

```
Company: RetailMax Solutions
Industry: Retail & E-commerce
Priority Score: 8.5/10

Summary:
RetailMax Solutions is a leading omnichannel retail company with 150+ stores 
and a rapidly growing e-commerce platform serving 2M+ customers annually.

Pain Points:
• Managing customer feedback across multiple channels
• High volume of social media complaints affecting brand reputation
• Need to improve NPS by 20%

How Lucidya Can Help:
Lucidya's AI-powered analytics can help RetailMax centralize feedback from 
all channels, identify trending issues in real-time, and provide actionable 
insights to improve customer experience.
```

### Generated Email

The system generates personalized emails like this:

```
Subject: Enhancing Customer Experience at RetailMax Solutions

Hi Sarah,

I hope this message finds you well! I came across RetailMax Solutions and was 
impressed by your rapid expansion in the omnichannel retail space. With over 
2 million customers annually, I can imagine the challenge of managing feedback 
across multiple channels, especially in today's digital landscape.

At Lucidya, we understand the pressure that comes with high volumes of customer 
complaints on social media and the need for real-time insights. Our AI-powered 
platform can help streamline your customer intelligence efforts by consolidating 
feedback from all channels and providing actionable insights.

I'd love to explore how we can support RetailMax in enhancing the customer 
experience further. Would you be open to a brief chat next week?

Best regards,
[Your Name]
Lucidya
https://lucidya.com
```

### JSON Output Structure

All results are saved in a structured JSON format that's easy to integrate with CRM systems:

```json
{
  "timestamp": "2025-10-17T06:23:37.371097",
  "total_companies_processed": 3,
  "success": true,
  "companies": [
    {
      "company_info": {
        "id": "comp_001",
        "name": "RetailMax Solutions",
        "industry": "Retail & E-commerce",
        ...
      },
      "research": {
        "summary": "...",
        "pain_points": [...],
        "priority_score": 8.5,
        ...
      },
      "outreach_email": {
        "recipient": {
          "name": "Sarah Al-Mansouri",
          "title": "Chief Marketing Officer",
          "email": "sarah.almansouri@retailmax-solutions.com"
        },
        "subject": "...",
        "body": "...",
        "personalization_elements": [...]
      }
    }
  ]
}
```

---

## Tech Stack

### Core Technologies

The system is built using modern Python tools and frameworks:

- **Python 3.10+** - The programming language
- **LangChain** - Provides abstractions and tools for working with LLMs
- **LangGraph** - Enables multi-agent workflow orchestration with state management
- **OpenAI GPT-4o-mini** - The AI model used for company research and email generation
- **Pydantic** - Handles data validation and settings management
- **Streamlit** - Powers the web interface

### Key Libraries

The main dependencies include:

- `langchain` - Core LLM orchestration framework
- `langchain-openai` - Integration with OpenAI's API
- `langgraph` - State machine workflow management
- `pydantic` - Type-safe data models and validation
- `python-dotenv` - Environment variable management
- `streamlit` - Interactive web interface framework

---

## Development

### Testing with Different Scenarios

The system currently uses mock data for demonstration purposes. To test with different scenarios:

1. Modify the company data in `data/companies.json` to add or change target companies
2. Update employee data in `data/employees.json` to change contact information
3. Adjust the `MAX_COMPANIES` setting in `.env` to process more or fewer companies
4. Change the `OPENAI_MODEL` in `.env` to experiment with different AI models
5. Review the generated outputs in the `output/` directory to see results

### Extending the System

The modular architecture makes it straightforward to extend functionality:

- **Add new agents** - Create new agent classes in the `agents/` directory following the existing pattern
- **Integrate real data sources** - Replace `mock_data.py` with API integrations to LinkedIn, Clearbit, or other data providers
- **Customize email templates** - Modify the `EmailGeneratorAgent` class to change email tone, structure, or content
- **Add new workflow steps** - Extend `workflow.py` with new nodes to add additional processing steps

---

## Troubleshooting

### "OPENAI_API_KEY not found" Error

If you see this error, it means the system can't find your API key:

- Make sure you've created a `.env` file in the project root directory
- Verify that the `.env` file contains `OPENAI_API_KEY=your_actual_key_here` (replace with your real key)
- Check that your API key is valid and has credits available in your OpenAI account
- After creating or modifying the `.env` file, restart your terminal or command prompt

### Import Errors

If you encounter import errors when running the code:

- Run `pip install -r requirements.txt` to ensure all dependencies are installed
- Verify that you're using Python 3.10 or higher (check with `python --version`)
- Make sure you're using a virtual environment and that it's activated
- If issues persist, try recreating the virtual environment from scratch

### JSON Parsing Errors

If the system has trouble parsing AI responses:

- The system includes fallback logic to handle parsing issues, but if problems persist, check the OpenAI API status
- Try adjusting the temperature setting in the agent configuration files if responses are inconsistent
- Review the error messages in the terminal output for more specific information

---

## Security & Privacy

### Best Practices

The system follows several security best practices:

- API keys are stored in `.env` files which are excluded from version control via `.gitignore`
- The system uses only publicly available company information for research
- Employee contact data in the demo uses mock data - no real personal information is used
- The data structure is designed to be GDPR-compliant, with clear separation between company and personal data

### Future Considerations

For production use, consider implementing:

- Rate limiting on API calls to prevent excessive usage
- Unsubscribe tracking and management for email outreach
- Integration with do-not-contact lists
- Human review workflow before sending emails
- Audit logging for compliance purposes

---

## Documentation

For detailed information about the system architecture and design decisions, see the comprehensive design document:

- **[Part 1 – System Design.md](Part%201%20–%20System%20Design.md)** - Complete system architecture, component descriptions, and workflow details

---

## Future Enhancements

The system is designed to be extensible. Potential improvements include:

- Integration with real data sources like LinkedIn Sales Navigator, Clearbit, or Crunchbase
- Email sending integration using SMTP or services like SendGrid
- Response handling and conversation management for follow-up emails
- Analytics dashboard to track email performance and engagement metrics
- CRM integration with Salesforce, HubSpot, or other popular platforms
- Calendar booking integration to schedule meetings directly from emails
- Multi-language support for international outreach

---

## License

This project is created as a technical demonstration. See the LICENSE file for details.

---

## Contributing

Contributions are welcome! If you have ideas for improvements, bug fixes, or new features, please feel free to submit a Pull Request. When contributing:

- Follow the existing code style and structure
- Add comments for complex logic
- Update documentation as needed
- Test your changes before submitting

---

## Contact

For questions, suggestions, or issues, please open an issue on GitHub. We're happy to help and always interested in feedback.

---

**Ready to get started? Run `python main.py` to begin generating leads!**
