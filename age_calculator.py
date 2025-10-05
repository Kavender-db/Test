from datetime import date

# Step 1: Get input for date of birth
birth_day = int(input("Enter your birth day (1-31): "))
birth_month = int(input("Enter your birth month (1-12): "))
birth_year = int(input("Enter your birth year (e.g., 1998): "))

# Step 2: Get today's date from system
today = date.today()
current_day = today.day
current_month = today.month
current_year = today.year

# Step 3: Calculate age
year = current_year - birth_year
month = current_month - birth_month
day = current_day - birth_day

# Adjust for negative day
if day < 0:
    month -= 1
    # Get number of days in previous month
    if current_month == 1:
        prev_month = 12
        prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_year = current_year

    # Get days in previous month
    from calendar import monthrange
    days_in_prev_month = monthrange(prev_year, prev_month)[1]
    day += days_in_prev_month

# Adjust for negative month
if month < 0:
    year -= 1
    month += 12

# Output result
print(f"\nyou wasted: {year} year(s), {month} month(s), and {day} day(s).")
