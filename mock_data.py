"""
Mock data for company identification and testing.
Data is loaded from JSON files for easier management.
"""

import json
from typing import List
from pathlib import Path
from models import Company, Employee


# Path to data directory
DATA_DIR = Path(__file__).parent / "data"


def _load_companies() -> List[Company]:
    """Load companies from JSON file."""
    companies_file = DATA_DIR / "companies.json"
    
    if not companies_file.exists():
        print(f"Warning: {companies_file} not found. Using empty list.")
        return []
    
    with open(companies_file, 'r', encoding='utf-8') as f:
        companies_data = json.load(f)
    
    # Convert JSON data to Company objects
    companies = [Company(**company_data) for company_data in companies_data]
    return companies


def _load_employees() -> dict:
    """Load employees from JSON file and organize by company_id."""
    employees_file = DATA_DIR / "employees.json"
    
    if not employees_file.exists():
        print(f"Warning: {employees_file} not found. Using empty dict.")
        return {}
    
    with open(employees_file, 'r', encoding='utf-8') as f:
        employees_data = json.load(f)
    
    # Convert JSON data to Employee objects and group by company_id
    employees_by_company = {}
    for emp_data in employees_data:
        employee = Employee(**emp_data)
        company_id = employee.company_id
        
        if company_id not in employees_by_company:
            employees_by_company[company_id] = []
        
        employees_by_company[company_id].append(employee)
    
    return employees_by_company


# Load data on module import
MOCK_COMPANIES: List[Company] = _load_companies()
MOCK_EMPLOYEES: dict = _load_employees()


def get_mock_employees(company_id: str) -> List[Employee]:
    """
    Get mock employees for a given company from loaded data.
    
    Args:
        company_id: The company identifier
        
    Returns:
        List of Employee objects (decision-makers)
    """
    return MOCK_EMPLOYEES.get(company_id, [])


def get_all_companies() -> List[Company]:
    """Get all mock companies."""
    return MOCK_COMPANIES


def get_company_by_id(company_id: str) -> Company:
    """Get a specific company by ID."""
    for company in MOCK_COMPANIES:
        if company.id == company_id:
            return company
    raise ValueError(f"Company with ID {company_id} not found")


