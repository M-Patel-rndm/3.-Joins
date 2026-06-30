# 3.joins.py

print("📌 Database: company_db\n")

# 1. Display employee name with department name
print("1. Display employee name with department name")
print("""
SELECT e.emp_name, d.dept_name
FROM employees e
JOIN departments d
ON e.dept_id = d.dept_id;
""")

# 2. Display employees earning more than 50,000
print("2. Display employees earning more than 50,000")
print("""
SELECT *
FROM employees
WHERE salary > 50000;
""")

# 3. Display department-wise total salary
print("3. Display department-wise total salary")
print("""
SELECT dept_id,
       SUM(salary) AS total_salary
FROM employees
GROUP BY dept_id;
""")

# 4. Display departments with more than 2 employees
print("4. Display departments with more than 2 employees")
print("""
SELECT dept_id,
       COUNT(*) AS total_employees
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 2;
""")

# 5. Display employees without a department
print("5. Display employees without a department")
print("""
SELECT e.emp_name
FROM employees e
LEFT JOIN departments d
ON e.dept_id = d.dept_id
WHERE d.dept_id IS NULL;
""")