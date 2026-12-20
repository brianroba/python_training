# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.

numbers=list(range(11))
num=int(input('Enter Number:'))
print(numbers)

for i in numbers:
    mult=num*i
    print(f'{i}*{num}={mult}')