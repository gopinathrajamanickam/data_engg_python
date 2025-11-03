# operations.py - Python Operations

# ARTITHMETIC OPERATIONS

revenue = 100000
costs = 65000
profit = revenue - costs

print("Financial Calculations:")
print(f"Revenue: ${revenue:,}")
print(f"Costs: ${costs:,}")
print(f"Profit: ${profit:,}")
print(f"Profit Margin: {(profit / revenue) * 100:.2f}%")

print("\n" + "="*50 + "\n")

# STRING OPERATIONS
first_name = "Gopinath"
last_name = "Rajamanickam"
full_name = first_name + " " + last_name # concatenation

email= f"{first_name.lower()}.{last_name.lower()}@company.com"
print("Full name : ", full_name)
print("Email : ", email)
print(f"Name Length : {len(full_name)} charecters")
print(f"Name in Uppercase : {full_name.upper()}")

print("\n" + "="*50 + "\n")


# COMPARISON OPERATIONS

target_sales = 120000
actual_sales = 135000

print("Sales Performance:")
print(f"Target Met: {actual_sales >= target_sales}")
print(f"Exceeded Target by: ${actual_sales - target_sales:,}")

if actual_sales > target_sales:
    bonus_percentage = 10 
    print(f"Bonus Earned: {bonus_percentage}% of sales")
else:
    bonus_percentage = 0
    print("No Bonus Earned")

print("\n" + "="*50 + "\n")

# LOGICAL OPERATIONS
has_python_skill = True
has_sql_skill = True
has_ml_skill = False 


is_qualified = has_python_skill and has_sql_skill
print("Candidate Qualification: ", is_qualified)

is_cloud_ready = has_python_skill and has_sql_skill and has_ml_skill
print("Cloud Role Ready: ", is_cloud_ready)


print("\n" + "="*50 + "\n")

# LIST OPERATIONS 
monthly_sales = [10000, 12000, 15000, 13000, 17000, 16000]

print("Sales Analytics")
print(f"Total Sales : $ {sum(monthly_sales):,}")
print(f"Average Monthly Sales : $ {sum(monthly_sales)/len(monthly_sales):,.2f}")
print(f"Highest Sales Month : $ {max(monthly_sales):,}")
print(f"Lowest Sales Month : $ {min(monthly_sales):,}")
print(f"Number of months : {len(monthly_sales)}")