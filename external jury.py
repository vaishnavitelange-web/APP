import re

date = input("Date: ")

pattern = r'(\d{2})/(\d{2})/(\d{4})'

# Extract date parts
result = re.search(pattern, date)

if result:
    day = result.group(1)
    month = result.group(2)
    year = result.group(3)

    print("Expected Output")
    print("Day:", day)
    print("Month:", month)
    print("Year:", year)
else:
    print("Invalid date format")