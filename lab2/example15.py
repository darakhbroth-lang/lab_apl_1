amount = int(input("Enter top-up amount: "))

while amount < 0:
    print("Invalid amount")
    amount = int(input("Enter top-up amount: "))

print("Accepted : ",amount,"KHR")


