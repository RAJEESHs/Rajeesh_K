x=int(input("Enter a Number: "))
if(x%2==0):
    x=x-1
result=[]
for i in range(x):
    if i%2==0:
        result.append(i+1)
print("Result:"+", ".join(map(str, result)))