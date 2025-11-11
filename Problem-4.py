numbers = [1,2,8,9,12,46,76,82,15,20,30]
result = {}

for i in range(1, 10):
    sum=0
    for n in numbers:
        if n%i==0:
            sum+=1
    result[i] = sum

print(result)