import pandas as pd
from management.models import Department

file_path = './tables/Tmc Names_ Department.xlsx'
data = pd.read_excel(file_path)

for _, row in data.iterrows():
    department = Department(
        name=row['Name'],
        description=row.get('Description', ''),
    )
    department.save()

print("Departments uploaded successfully!")