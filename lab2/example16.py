for lock in range(1,6):
    if lock == 4:
        print("Lock founded")
        break
    print("Checking Locker : ",lock)

for seat in range(1,6):
    if seat == 3:
        print("Lock founded")
        continue
    print("Available : ",seat)


for row in range(1,6):
    for seat in range(1,6):
        print("Row : ",row, "Seat : ",seat)