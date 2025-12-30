n=int(input("Enter the number of days:"))

year= int(n/365)
week=int((n%365)/7)
days=int((n%365)%7)

print("Number of Years:",year)
print("Number of week:",week)
print("Number of days:",days)