num=int(input("enter a no. "))
sum = 0
temp = num

while temp!=0:
    digit = temp%10
    temp//=10
    sum = sum+ digit

print(sum)