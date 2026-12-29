# Write a program to check whether it is weekend or weekday 

day = input("Enter a day : ")
day = day.lower()
weekday = ['monday','utsday','wednesday','thrusday','friday']
weekend = ['saturday','sunday']
if day in weekday:
    print("Weekday")
elif day in weekend:
    print("Weekend")
else:
    print("Enter valid day")