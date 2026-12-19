daily_saving = 2000
daily_total = 0

for day in range(1, 6):
    daily_total += daily_saving
    print("Day",day, "Total : ", daily_total, "KHR")

print("Final Saving : " , daily_total , "KHR")