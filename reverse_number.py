n=int(input("Enter 4 digit number="))
temp=n
rev=0
while temp!=0:
    d=temp%10
    rev=(rev*10)+d
    temp=temp//10

print("Reverse of 4 digit number=",rev)