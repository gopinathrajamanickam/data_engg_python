# data_types.py - Understanding Python Data Types

# 1. LISTS - Orderred mutable collections 
sales_data = [12200,15000,18000,14000,20000]
print("Sales Data :", sales_data)
print("First Month Sales :", sales_data[0])
print("Last Month Sales :", sales_data[-1])

# Adding to list 
sales_data.append(22000)
print("After adding new month:", sales_data)

# List slicing 
first_three_months = sales_data[0:3]
print("First three months sales:", first_three_months)

print("\n" + "="*50 + "\n")

# 2. TUPLES - Ordered, immutable collections 
database_config = ("localhost", 5432, "postgress","mydb")
host,port,user,database = database_config
print(f"Database Config: {host}:{port}/{database} (user:{user})")

print("\n" + "="*50 + "\n")

# 3. DICTIONARIES - Key-value pairs ( like JSON ) 
employee = {
    "name": "Gopinath",
    "role": "AI Data Engineer",
    "skills":["Python","SQL","Machine Learning"],
    "experience_years": 20,
    "is_remote": True
}

print("Employee Data (Dictionary}:")
print(f"Name: {employee['name']}")
print(f"Role: {employee['role']}")
print(f"Skills: {', '.join(employee['skills'])}")


# Adding new key 

employee["location"] = "Manteca"
print(f"Location: {employee['location']}")

print("\n" +"="*50 + "\n")

# 4. SETS - Unordered, unique collections
skills_team_a = {"python", "SQL", "AWS", "Docker"}
skills_team_b = {"Java", "SQL", "Kubernetes", "Docker"}

# Set Operations 
common_skills = skills_team_a & skills_team_b # intersection
all_skills = skills_team_a | skills_team_b # union 
unique_to_a = skills_team_a - skills_team_b # difference

print("Common Skills:", common_skills)
print("All Skills:", all_skills)
print("Skills unique to Team A:", unique_to_a)

print("\n" + "="*50 + "\n")


# 5. TYPE CHECKING
print("Type Checking "  )
print(f"sales data is {type(sales_data)}")
print(f"database_config is {type(database_config)}")
print(f"employee is {type(employee)}")
print(f"skills_team_a is {type(skills_team_a)}")    


print("\n" + "="*50 + "\n")
