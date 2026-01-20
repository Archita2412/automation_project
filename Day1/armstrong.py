
num=int(input("enter a no. "))
sum = 0
temp = num

while temp!=0:
    digit = temp%10
    temp//=10
    sum=sum+(digit*digit*digit)

if sum==num:
    print("yes")
else:
    print("no")

# num = int(input("Enter a number: "))
# sum = 0
# temp = num

# while temp != 0:
#     digit = temp % 10
#     temp //= 10  # Integer division
#     sum = sum + (digit ** 3)

# if sum == num:
#     print("Yes, it's an Armstrong number.")
# else:
#     print("No, it's not an Armstrong number.")

