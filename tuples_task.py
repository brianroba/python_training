# 1. Add 60 to the end, Replace 30 with 35
numbers=(10,20,30,40,50)

numbers=list(numbers)
print(type(numbers))
numbers.append(60)
numbers[2]=35
numbers=tuple(numbers)
print(numbers)

# 2. Arrange the elements in ascending order
values=(15,5,30,25,10)
print(sorted(values))

# 3. Count occurences of "banana", Remove all occurences of "banana"
fruits=("apple","banana","cherry","banana","mango","banana")
print(fruits.count("banana"))

fruits=list(fruits)
fruits=fruits[0:1]+fruits[2:3]+fruits[4:5]
fruits=tuple(fruits)
print(fruits)

# 4. Reverse the order of elements using sort method
names = ("Alice", "Bob", "Charlie", "David")
names=list(names)
names.sort(reverse=True)
names=tuple(names)
print(names)

# 5. Add "yellow" at index 1,Extend with ["purple", "orange"]
colors = ("red", "blue", "green")
colors=list(colors)
colors.insert(1,"yellow")
colors2=["purple","orange"]
colors.extend(colors2)
colors=tuple(colors)
print(colors)