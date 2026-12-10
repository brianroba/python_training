""" 
Convert a float to an integer with an inbuilt function in Python
temp = 56.8926 to 57
Convert the float below to give the results as follows
temp = 56.8926 to 56.89 
Convert the float below to give the results as follows
temp = 56.8926 to 56.893 
Convert the float below to give the results as follows
temp=56.8926 to 8.926 
NB: Use string  slice & concatenation, but have result as float 
 """
# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57
temp = 56.8926 
temp2=(round(temp,0))
print(int(temp2))

# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89
temp = 56.8926
print(round(temp,2))

# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893
temp = 56.8926
print(round(temp,3))

# Convert the float below to give the results as follows
# temp=56.8926 to 8.926
