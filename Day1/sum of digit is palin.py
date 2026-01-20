num=int(input("enter a no "))
reversed=0
sum=0

while num!=0:
    digit=num%10
    num//=10
    sum=sum+digit
temp=sum

while temp!=0:
    rem=temp%10
    reversed=reversed*10+rem
    temp//=10

if sum==reversed:
    print("palindrome")
else:
    print("not palindrome")



