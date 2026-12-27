from math import sqrt
#brute force method to find factors of a number
n=20
result=[]
for i in range(1, n + 1):
    if n % i == 0:
        result.append(i)
print(result)
# better method to find factors of a number
result=[]
for i in range(1,n//2+1):
    if n%i==0:
        result.append(i)
result.append(20)        
print(result)
#optimal method to find factors of a number
result=[]
for i in range(1,int(sqrt(n))+1):
    if n%i==0:
        result.append(i)
        if i!=n//i:
            result.append(n//i)
    result.sort()        
print(result)
