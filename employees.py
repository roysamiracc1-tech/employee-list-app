# Employee List App
# Static list of employees with their details

employees = [
    {
        "id": 1001,
        "name": "Alice Johnson",
        "department": "Engineering",
        "position": "Senior Software Engineer",
        "email": "alice.johnson@company.com"
    },
    {
        "id": 1002,
        "name": "Bob Smith",
        "department": "Marketing",
        "position": "Marketing Manager",
        "email": "bob.smith@company.com"
    },
    {
        "id": 1003,
        "name": "Carol Davis",
        "department": "Human Resources",
        "position": "HR Specialist",
        "email": "carol.davis@company.com"
    },
    {
        "id": 1004,
        "name": "David Wilson",
        "department": "Engineering",
        "position": "Junior Developer",
        "email": "david.wilson@company.com"
    },
    {
        "id": 1005,
        "name": "Emma Brown",
        "department": "Sales",
        "position": "Sales Executive",
        "email": "emma.brown@company.com"
    }
]

def display_employees():
    """Display all employees in a formatted table"""
    print("\n" + "="*70)
    print(f"{'ID':<8} {'Name':<20} {'Department':<20} {'Position':<20}")
    print("="*70)
    for emp in employees:
        print(f"{emp['id']:<8} {emp['name']:<20} {emp['department']:<20} {emp['position']:<20}")
    print("="*70 + "\n")

def get_employee_by_id(emp_id):
    """Get employee details by ID"""
    for emp in employees:
        if emp['id'] == emp_id:
            return emp
    return None

if __name__ == "__main__":
    display_employees()
    
    # Example: Get a specific employee
    emp = get_employee_by_id(1001)
    if emp:
        print(f"Employee Details: {emp['name']}")
        print(f"Email: {emp['email']}")
        print(f"Position: {emp['position']} in {emp['department']}\n")