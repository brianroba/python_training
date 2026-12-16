person={
    'name':'Alex',
    'age':30,
    'city':'Kisumu',
    'id':234454556,
    'name':'mike'
}

print(person)
print(type(person))

# display values
print(person['name'])
print(person['city'])

#add
person['state']='Kenya'
print(person)

# Update
person['age']=40
print(person)

# add occupation
person['occupation']='Doctor'
print(person)