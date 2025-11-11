x=int(input("Enter a Number: "))
result=[]
for i in range(x):
    result.append(2*i+1)
print("Result:"+", ".join(map(str, result)))