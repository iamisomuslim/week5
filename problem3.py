#Build Multiples
def build_multiples(n=int(),count=int()):
    multiples=[]
    for i in range(1,count+1):
        multiple=n*i
        multiples.append(multiple)
    return multiples
print(build_multiples(3,2))


