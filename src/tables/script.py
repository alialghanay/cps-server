import os
import sys

# Add project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + "/..")

# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cps.settings")  # Replace 'cps' with your project name

import django
django.setup()

import django
import pandas as pd
from management.models import SubOrgan, Organ
import difflib

# Set up the Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "your_project.settings")  # Replace 'your_project' with your Django project name
django.setup()

def find_closest_match(input_type, valid_types):
    """
    Find the closest match for a given input string from a list of valid strings.
    """
    matches = difflib.get_close_matches(input_type, valid_types, n=1, cutoff=0.7)  # 70% similarity threshold
    return matches[0] if matches else None

# Load the Excel file
file_path = './tables/sub-organ.xlsx'
data = pd.read_excel(file_path)

# Get all valid types from the SystemType model
valid_types = {organ.name.lower(): organ for organ in Organ.objects.all()}

# Iterate through rows in the data
for _, row in data.iterrows():
    # Normalize the 'Type' field from the Excel file
    input_type = row['Organ'].strip().lower()  # Remove extra spaces and make lowercase

    # Find the closest match from the valid types
    closest_match = find_closest_match(input_type, valid_types.keys())

    if not closest_match:
        print(f"Type '{row['Organ']}' not found or no close match. Skipping.")
        continue

    # Get the corresponding SystemType object
    organ_type = valid_types[closest_match]

    # Create the Organ instance
    subOrgan = SubOrgan(
        name=row['Suborgan'].strip(),  # Remove extra spaces from organ name
        organ=organ_type
    )
    subOrgan.save()

print("Organs uploaded successfully!")