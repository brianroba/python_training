fruits={'Apple','Mango','lemon','Banana','oranges','Apple','lemon'}

print(fruits)
print(type(fruits))

# add
fruits.add("cherry")
print(fruits)

# update->add multiple items
fruits.update(['pineapple','watermelon'])
print(fruits)

# remove(item)
fruits.remove('Mango')
print(fruits)
# discard(item)

# .clear()
fruits.clear()
print(fruits)

# Task - Slide 39
days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
days.remove('friday')
days.remove('sunday')
print(days)

days.update(['friday','sunday'])
print(days)