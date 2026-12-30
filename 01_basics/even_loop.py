a= int(input("Enter a number to till when you wanted to see even odd "))

for i in range(1,a+1):
    if i%2==0:
        print(f"{i} is Even")
    else:
        print(f"{i} is Odd")