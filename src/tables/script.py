from user.models import User, Employee

# Retrieve the existing user based on username
user = User.objects.get(username="anas.mag.96")  # Replace with the username you want

# Copy the user's data
user_data = {
    "username": user.username,
    "first_name": user.first_name,
    "last_name": user.last_name,
    "email": user.email,
    "phone_number": user.phone_number,
    "address": user.address,
    "password": user.password,  # Note: This is the hashed password
    "is_staff": user.is_staff,
    "is_active": user.is_active,
    "date_joined": user.date_joined,
    "last_login": user.last_login,
}

# Delete the existing user
user.delete()

# Create a new Employee with the copied data
employee = Employee.objects.create(**user_data, role="reception")  # Change the role if needed

# Print the new employee details
print(employee)