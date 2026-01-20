num = int(input("enter a no. "))
original = num
reversed=0

while num!=0:
   rem=num%10
   reversed=reversed*10+rem
   num//=10

if original==reversed:
   print( "is palindrome")
else:
   print("not palindrome")