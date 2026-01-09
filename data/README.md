# 📊 Mock Data Directory

This directory contains sample company and employee data for the Lead Generation system.

---

## 📁 Files

### **JSON Files (Currently Used)**
- **`companies.json`** - Target company profiles
- **`employees.json`** - Decision-makers at each company

### **CSV Files (Alternative Format)**
- **`companies.csv`** - Same data in CSV format
- **`employees.csv`** - Same data in CSV format

**Note:** The system currently uses **JSON files**. CSV files are provided as reference.

---

## 🔧 How It Works

The `mock_data.py` file automatically loads data from JSON files on startup:

```python
# Data is loaded automatically
from mock_data import get_all_companies, get_mock_employees

# Use the data
companies = get_all_companies()
employees = get_mock_employees("comp_001")
```

---

## ➕ Adding New Companies

### **Option 1: Edit JSON Directly**

Edit `companies.json` and add a new company:

```json
{
  "id": "comp_004",
  "name": "Your Company Name",
  "industry": "Your Industry",
  "size": "Medium",
  "website": "https://yourcompany.com",
  "location": "City, Country",
  "description": "Company description here...",
  "challenges": [
    "Challenge 1",
    "Challenge 2",
    "Challenge 3"
  ],
  "tech_stack": [
    "Tool 1",
    "Tool 2"
  ],
  "revenue_range": "$10M-$50M",
  "employee_count": 200
}
```

Then add employees in `employees.json`:

```json
{
  "id": "emp_004_1",
  "name": "John Doe",
  "title": "VP of Marketing",
  "department": "Marketing",
  "email": "john.doe@yourcompany.com",
  "company_id": "comp_004",
  "decision_maker": true,
  "linkedin_url": "https://linkedin.com/in/johndoe"
}
```

### **Option 2: Edit in Excel (CSV)**

1. Open `companies.csv` in Excel
2. Add a new row with company details
3. Save the file
4. Convert to JSON (see conversion script below)

---

## 📊 Data Schema

### **Company Fields**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | ✅ | Unique identifier (e.g., "comp_004") |
| `name` | string | ✅ | Company name |
| `industry` | string | ✅ | Industry sector |
| `size` | string | ✅ | "Small", "Medium", "Large", or "Enterprise" |
| `website` | string | ✅ | Company website URL |
| `location` | string | ✅ | City, Country |
| `description` | string | ✅ | Company overview (2-3 sentences) |
| `challenges` | array | ✅ | List of business challenges |
| `tech_stack` | array | ✅ | List of current tools/technologies |
| `revenue_range` | string | ✅ | Revenue range (e.g., "$10M-$50M") |
| `employee_count` | integer | ✅ | Number of employees |

### **Employee Fields**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | ✅ | Unique identifier (e.g., "emp_004_1") |
| `name` | string | ✅ | Full name |
| `title` | string | ✅ | Job title |
| `department` | string | ✅ | Department name |
| `email` | string | ✅ | Email address |
| `company_id` | string | ✅ | Links to company (e.g., "comp_004") |
| `decision_maker` | boolean | ✅ | Is this person a decision-maker? |
| `linkedin_url` | string | ❌ | LinkedIn profile URL (optional) |

---

## 🔄 CSV to JSON Conversion

If you prefer editing in Excel, use this Python script to convert CSV to JSON:

```python
import csv
import json

# Convert companies
with open('companies.csv', 'r') as f:
    reader = csv.DictReader(f)
    companies = []
    for row in reader:
        # Convert employee_count to integer
        row['employee_count'] = int(row['employee_count'])
        # Note: You'll need to manually add challenges and tech_stack arrays
        companies.append(row)

with open('companies.json', 'w') as f:
    json.dump(companies, f, indent=2)
```

**Note:** CSV doesn't support nested arrays, so you'll need to add `challenges` and `tech_stack` manually in JSON.

---

## 🎯 Industry-Specific Examples

### **Retail**
```json
{
  "industry": "Retail & E-commerce",
  "challenges": [
    "Managing customer feedback across multiple channels",
    "High volume of social media complaints",
    "Need to improve Net Promoter Score (NPS)"
  ],
  "tech_stack": ["Salesforce", "Zendesk", "Shopify"]
}
```

### **Banking**
```json
{
  "industry": "Banking & Financial Services",
  "challenges": [
    "Customer service call volumes overwhelming support teams",
    "High customer churn rate",
    "Multi-language customer support needed"
  ],
  "tech_stack": ["Microsoft Dynamics", "Genesys", "Oracle CRM"]
}
```

### **Healthcare**
```json
{
  "industry": "Healthcare",
  "challenges": [
    "Patient feedback management across multiple locations",
    "Need to track patient satisfaction scores",
    "Compliance with healthcare regulations"
  ],
  "tech_stack": ["Epic", "Salesforce Health Cloud"]
}
```

### **Technology**
```json
{
  "industry": "Technology & SaaS",
  "challenges": [
    "High customer support ticket volume",
    "Need to reduce churn through better customer insights",
    "Want to implement proactive customer success"
  ],
  "tech_stack": ["Intercom", "Zendesk", "Segment"]
}
```

---

## 🧪 Testing Your Data

After adding companies, verify the data loads correctly:

```bash
python -c "from mock_data import get_all_companies; print(f'Loaded {len(get_all_companies())} companies')"
```

Expected output:
```
Loaded 3 companies  # Or however many you have
```

---

## 📝 Best Practices

### **Company Data Quality**

1. **Specific Challenges**: Be specific about pain points
   - ❌ Bad: "Need better analytics"
   - ✅ Good: "Need to analyze customer conversations to identify service improvement areas"

2. **Quantifiable Goals**: Include numbers when possible
   - ✅ "Need to improve NPS by 20%"
   - ✅ "Reduce response time from 24h to 2h"

3. **Real Tech Stack**: Use actual tools they likely use
   - Research common tools in their industry

4. **Accurate Company Size**: Match employee count to revenue
   - Small: 1-50 employees
   - Medium: 51-500 employees
   - Large: 501-5000 employees
   - Enterprise: 5000+ employees

### **Employee Data Quality**

1. **Realistic Names**: Match the region/culture
   - Middle East: Arabic names common
   - Include diverse backgrounds

2. **Right Titles**: Use industry-standard titles
   - VP of Marketing, CMO, Head of Customer Experience
   - Director of Analytics, Customer Success Lead

3. **Decision Makers**: Focus on senior roles
   - C-level (CMO, CXO)
   - VP-level
   - Director-level

---

## 🔐 Privacy Note

**All data in this directory is fictional** for demonstration purposes. Do not include real:
- Personal information
- Actual email addresses
- Real company details without permission

---

## 🚀 Quick Add Template

Copy this template to add a new company quickly:

```json
// companies.json
{
  "id": "comp_00X",
  "name": "",
  "industry": "",
  "size": "Medium",
  "website": "https://",
  "location": "",
  "description": "",
  "challenges": [],
  "tech_stack": [],
  "revenue_range": "$",
  "employee_count": 0
}

// employees.json
{
  "id": "emp_00X_1",
  "name": "",
  "title": "",
  "department": "",
  "email": "",
  "company_id": "comp_00X",
  "decision_maker": true,
  "linkedin_url": "https://linkedin.com/in/"
}
```

---

**Need help?** Check the existing data for examples .
