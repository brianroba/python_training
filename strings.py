my_name="Brian Roba"

print(my_name)
print(type(my_name))

first_name="TechCamp"
last_name="Kenya"

num1="30"
num2="20"

total=num1+num2
full_name=first_name+" "+last_name

print(total)
print(full_name)

text="I am a python Developer"

print(text[5])
print(text[-20])

# h
print(text[10])

#e
print(text[-2])

#python
print(text[7:13])

#Developer
print(text[14:23])

print(len(text))

text1="    python programming   "
text2=text1.strip()

print(text1.upper())
print(text2)

print(text2.capitalize())
print(text2.title())

text3="    techCAMP KENya   "
#clean text3 to "Techcamp Kenya"
print(text3.strip().lower().title())
