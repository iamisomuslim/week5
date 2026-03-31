#Count Readings Above Threshold
def count_above(numbers,num):
    count=0
    for i in numbers:
        if i > num:
            count+=1
    return count
numbers1=[12,23,34,13,14,24] 
print(count_above(numbers1,14))      
