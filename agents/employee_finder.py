"""
Employee Finder Agent - Identifies relevant decision-makers at target companies.
"""

from typing import List
from models import Company, Employee
from mock_data import get_mock_employees


class EmployeeFinderAgent:
    """
    Agent responsible for finding relevant employees (decision-makers) at target companies.
    
    In production, this would integrate with LinkedIn API, ZoomInfo, or similar services.
    For the prototype, it uses mock data.
    """
    
    def __init__(self):
        """Initialize the Employee Finder Agent."""
        pass
    
    def find_decision_makers(self, company: Company) -> List[Employee]:
        """
        Find relevant decision-makers at a company.
        
        Args:
            company: Company object to find employees for
            
        Returns:
            List of Employee objects (decision-makers in marketing, CX, analytics)
        """
        # In production, this would:
        # 1. Query LinkedIn API for employees with relevant titles
        # 2. Filter by department (Marketing, Customer Experience, Analytics)
        # 3. Prioritize by seniority level (VP, Director, Head)
        # 4. Verify contact information
        # 5. Check if they're likely decision-makers
        
        # For prototype, use mock data
        employees = get_mock_employees(company.id)
        
        if not employees:
            # Generate fallback employee if none found
            employees = self._generate_fallback_employee(company)
        
        return employees
    
    def _generate_fallback_employee(self, company: Company) -> List[Employee]:
        """Generate a generic employee as fallback."""
        domain = company.website.replace("https://", "").replace("http://", "")
        
        return [
            Employee(
                id=f"emp_{company.id}_fallback",
                name="Marketing Director",
                title="Director of Marketing",
                department="Marketing",
                email=f"marketing@{domain}",
                company_id=company.id,
                decision_maker=True
            )
        ]
    
    def prioritize_recipients(self, employees: List[Employee]) -> Employee:
        """
        Select the best recipient from a list of employees.
        
        Args:
            employees: List of potential recipients
            
        Returns:
            The highest priority employee
        """
        # Priority order of titles (simplified)
        title_priority = {
            "chief": 1,
            "cmo": 1,
            "cxo": 1,
            "vp": 2,
            "vice president": 2,
            "head": 3,
            "director": 4,
            "manager": 5
        }
        
        def get_priority(employee: Employee) -> int:
            title_lower = employee.title.lower()
            for keyword, priority in title_priority.items():
                if keyword in title_lower:
                    return priority
            return 10  # Default low priority
        
        # Sort by priority and return the highest
        sorted_employees = sorted(employees, key=get_priority)
        return sorted_employees[0] if sorted_employees else employees[0]


