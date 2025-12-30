print("Percentage Calculation")
math=int(input("Enter the marks of maths:"))
science=int(input("Enter the marks of science:"))
english=int(input("Enter the marks of english:"))
Art=int(input("Enter the marks of Art:"))
Geography=int(input("Enter the marks of geography:"))

total=math+science+english+Art+Geography
print("Total marks obtained:",total)
percentage=(total/500)*100
print("Percentage obtained",percentage,end="%")