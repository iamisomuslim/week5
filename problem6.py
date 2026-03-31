# Rotate Left
def rotate_left(numbers,steps):
    length = len(numbers)
    if length == 0:
        return numbers
    steps = steps % length
    elements = numbers[steps:] + numbers[:steps]
    return elements

print(rotate_left([1, 2, 3, 4, 5], 25678943223456789098765456789987678))

print(rotate_left([10, 20, 30], 2345453434567890987654323456789987654))