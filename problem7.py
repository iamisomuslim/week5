# Remove Duplicates
def remove_duplicates(numbers):
    newlist=[]
    for i in numbers:
        if i not￼ in newlist:
            newlist.append(i)
    return newlist


print(remove_duplicates([3, 1, 4, 1, 5, 9, 2, 6, 5, 3]))
print(remove_duplicates([7, 7, 7, 2, 2, 1]))