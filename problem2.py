#List Statistics
def list_stats(numbers):
    length=len(numbers)
    minimum=min(numbers)
    maximum=max(numbers)
    return(f"[{length},{minimum},{maximum}]")
numbers1=[12,45,76,87,43,19]
print(list_stats(numbers1))