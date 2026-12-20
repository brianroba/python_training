# calculate the area of triangle
# height=20
# base=10
# area=0.5*base*height
# print(area)

def triangle_area(base,height):
    area=0.5*base*height
    print(area)

triangle1=triangle_area(10,20)
print(triangle1)
triangle2=triangle_area(30,60)
print(triangle2)
triangle3=triangle_area(10,15)
print(triangle3)

# calculate the area of a square
# length=10
# width=20
# area=length*width
# print(area)

def square_area(side):
    area=side*side
    return area

square1=square_area(40)
print(square1)
square2=square_area(60)
print(square2)

# rectangle
def rect_area(length,width):
    area=length*width
    return area

rect1=rect_area(10,5)
print(rect1)
rect2=rect_area(10,15)
print(rect2)

# create a function to login user

def login(email,password):
    correct_email='myemail@gmail.com'
    correct_password='Secret@123'
    if email==correct_email and password==correct_password:
        print('Access Granted')
    else:
        print('Access denied')

mail=input('Enter your email:')
password=input('Enter your Password:')

valid=login(mail,password)
print(valid)