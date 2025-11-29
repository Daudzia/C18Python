from datetime import date,datetime
today = date.today()
now = datetime.now()
print("Today's date is",today)
print("Current date and time is",now)
print("Date components:",today.year, today.month, today.day, now.hour)