amt=int(input("Enter the amount:"))
n1=amt//100
n2=((amt%100)//50)
n3=(((amt%100)%50)//10)
print("Number of 100 ruppees notes:",n1)
print("Number of 50 ruppees notes:",n2)
print("Number of 10 ruppees notes:",n3)