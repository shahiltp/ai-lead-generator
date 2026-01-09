"""
Configuration module for loading environment variables and application settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration class."""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    
    # System Configuration
    MAX_COMPANIES = int(os.getenv("MAX_COMPANIES", "3")) #this is the number of companies to process reduces cost
    OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "output"))
    
    # dummy Lucidya Product Information (for email generation)
    COMPANY_NAME = "Lucidya"
    COMPANY_WEBSITE = "https://lucidya.com"
    
    PRODUCT_DESCRIPTION = """
    Lucidya is a leading AI-powered customer intelligence platform that helps 
    organizations understand their customers through advanced analytics and 
    conversational intelligence.
    """
    
    KEY_FEATURES = [
        "Real-time social media monitoring and sentiment analysis",
        "AI-powered customer feedback analysis across multiple channels",
        "Advanced conversation analytics for customer support",
        "Predictive customer behavior insights",
        "Automated report generation and dashboards",
        "Multi-language support for global markets"
    ]
    
    USE_CASES = {
        "retail": "Track customer sentiment across social channels and improve product offerings",
        "banking": "Analyze customer conversations to enhance service quality and reduce churn",
        "telecom": "Monitor customer feedback in real-time to address service issues proactively",
        "hospitality": "Understand guest experiences and improve satisfaction scores",
        "ecommerce": "Analyze customer reviews and social mentions to optimize marketing",
        "healthcare": "Gather patient feedback and improve healthcare service delivery"
    }
    
    @classmethod
    def validate(this):
        """Validate that required configuration is present."""
        if not this.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found. Please create a .env file with your API key."
            )
        
        # to create output directory if it doesn't exist
        this.OUTPUT_DIR.mkdir(exist_ok=True)
        
        return True


if __name__ != "__main__":
    Config.validate()


