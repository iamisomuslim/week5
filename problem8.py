#Running Total
def running_total(numbers):
    total = []
    add = 0
    for i in numbers:
        total.append(i)
        
    return total
print(running_total([15000, 8500, 23000, 6000]))