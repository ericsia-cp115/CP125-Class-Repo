temps = [30, 32, 31, 35]

for i in range(len(temps) - 1):
    if temps[i + 1] > temps[i]:
        print("Day", i + 1, "was warmer than day", i)