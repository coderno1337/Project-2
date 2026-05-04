import csv
import random
import os

# Create data directory if not exists
os.makedirs('data', exist_ok=True)

# Finance Data
with open('data/finance.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Month', 'Revenue', 'Expenses', 'Profit', 'Budget_Marketing', 'Budget_R_and_D', 'Budget_Ops', 'Budget_HR', 'Cash_Flow_In', 'Cash_Flow_Out', 'AR_0_30', 'AR_31_60', 'AR_61_90', 'AR_90_plus'])
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    for m in months:
        rev = random.randint(50000, 100000)
        exp = random.randint(30000, 70000)
        writer.writerow([
            m, rev, exp, rev - exp,
            random.randint(5000, 15000), random.randint(10000, 25000), random.randint(20000, 40000), random.randint(5000, 10000),
            random.randint(40000, 90000), random.randint(30000, 80000),
            random.randint(10000, 30000), random.randint(5000, 15000), random.randint(1000, 5000), random.randint(500, 2000)
        ])

# Sales Data
with open('data/sales.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Month', 'Sales', 'Target', 'Region_North', 'Region_South', 'Region_East', 'Region_West', 'Cat_Electronics', 'Cat_Clothing', 'Cat_Home', 'Cat_Toys', 'Cat_Sports'])
    for m in months:
        sales = random.randint(1000, 5000)
        target = random.randint(2000, 4500)
        writer.writerow([
            m, sales, target,
            random.randint(200, 1000), random.randint(200, 1000), random.randint(200, 1000), random.randint(200, 1000),
            random.randint(300, 1500), random.randint(200, 1000), random.randint(200, 1200), random.randint(100, 800), random.randint(100, 800)
        ])

# CRM Data
with open('data/crm.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Month', 'CAC', 'CSAT', 'Demo_18_24', 'Demo_25_34', 'Demo_35_44', 'Demo_45_plus', 'Churn_Rate', 'Ticket_Billing', 'Ticket_Technical', 'Ticket_General'])
    for m in months:
        writer.writerow([
            m, random.uniform(10.0, 50.0), random.uniform(70.0, 99.0),
            random.randint(100, 500), random.randint(300, 800), random.randint(200, 600), random.randint(100, 400),
            random.uniform(1.0, 5.0),
            random.randint(50, 200), random.randint(100, 300), random.randint(30, 150)
        ])

# Production Data
with open('data/production.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Month', 'Output', 'Capacity', 'Defect_Rate', 'Downtime_Maintenance', 'Downtime_Breakdown', 'Downtime_Setup', 'Cost_Labor', 'Cost_Materials', 'Cost_Overhead', 'Inv_Raw', 'Inv_WIP', 'Inv_Finished'])
    for m in months:
        cap = random.randint(8000, 12000)
        out = int(cap * random.uniform(0.7, 0.95))
        writer.writerow([
            m, out, cap, random.uniform(0.5, 3.0),
            random.randint(10, 50), random.randint(5, 30), random.randint(10, 40),
            random.randint(10000, 20000), random.randint(15000, 30000), random.randint(5000, 10000),
            random.randint(1000, 5000), random.randint(500, 2000), random.randint(2000, 8000)
        ])

# Supply Chain Data
with open('data/supply_chain.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Month', 'On_Time_Delivery', 'Supplier_A_Score', 'Supplier_B_Score', 'Supplier_C_Score', 'Freight_Air', 'Freight_Sea', 'Freight_Land', 'Inv_Turnover', 'Lead_Time_Raw', 'Lead_Time_Pack'])
    for m in months:
        writer.writerow([
            m, random.uniform(85.0, 99.0),
            random.randint(70, 100), random.randint(60, 95), random.randint(80, 100),
            random.randint(5000, 15000), random.randint(2000, 8000), random.randint(3000, 10000),
            random.uniform(4.0, 12.0),
            random.randint(7, 21), random.randint(3, 14)
        ])

print("Data generated successfully.")
