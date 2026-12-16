fruits=('Apple','Banana','mango','Grapes','Strawberries')

print(fruits)
print(type(fruits))
print(fruits[1])
print(fruits[1:4])

# strawberries to lemon
# /convert to a list using list()
fruits=list(fruits)
print(type(fruits))
# modify
fruits[4]='lemon'
print(fruits)
# convert back to tuple using the tuple()
fruits=tuple(fruits)
print(fruits)

# add watermelon at the end of the tuple
fruits=list(fruits)
print(type(fruits))

fruits.append('watermelon')
print(fruits)
fruits=tuple(fruits)
print(fruits)

# days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
#1. Find wednesday using an index
#2. Using a function a find the length of the tuple.
#3. Replace Thursday with Thur
days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
print(days[2])
print(len(days))
days=list(days)
days[3]='thur'
print(days[3])
days=tuple(days)
print(days)