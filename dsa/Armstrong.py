n=1634
original = n
count=len(str(n))
total=0
while n>0:
    digit=n%10
    total+=digit**count
    n//=10
if total==original:
    print("The number is an Armstrong number")
else:
    print("The number is not an Armstrong number")        
