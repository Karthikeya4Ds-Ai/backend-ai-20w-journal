print('Addition: ', 1 + 2) 
print('Subtraction: ', 2 - 1)
print('Multiplication: ', 2 * 3)
print ('Division: ', 4 / 2)
print('Division: ', 6 / 2)
print('Division: ', 7 / 2)
print('Division without the remainder: ', 7 // 2)
print ('Division without the remainder: ',7 // 3)
print('Modulus: ', 3 % 2)
print('Exponentiation: ', 2 ** 3)

print('Floating Point Number, PI', 3.14)
print('Floating Point Number, gravity', 9.81)

print('Complex number: ', 1 + 1j)
print('Multiplying complex numbers: ',(1 + 1j) * (1 - 1j))

a = 3
b = 2

total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)

print('== Addition, Subtraction, Multiplication, Division, Modulus ==')

num_one = 3
num_two = 4

total = num_one + num_two
diff = num_two - num_one
product = num_one * num_two
div = num_two / num_one
remainder = num_two % num_one

print('total: ', total)
print('difference: ', diff)
print('product: ', product)
print('division: ', div)
print('remainder: ', remainder)

radius = 10
area_of_circle = 3.14 * radius ** 2
print('Area of a circle:', area_of_circle)

length = 10
width = 20
area_of_rectangle = length * width
print('Area of rectangle:', area_of_rectangle)

mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')

mass = 75
volume = 0.075
density = mass / volume 
print(density, 'Kg/m^3')

print(3 > 2)
print(3 >= 2)
print(3 < 2)
print(2 < 3)
print(2 <= 3)
print(3 == 2)
print(3 != 2)
print(len('mango') == len('avocado'))
print(len('mango') != len('avocado'))
print(len('mango') < len('avocado'))
print(len('milk') != len('meat'))
print(len('milk') == len('meat'))
print(len('tomato') == len('potato'))
print(len('python') > len('dragon'))

print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)

print('1 == 1', 1 == 1)
print('1 != 2', 1 != 2)
print('A in Asabeneh', 'A' in 'Asabeneh')
print('B not in Asabeneh', 'B' in 'Asabeneh')
print('coding' in 'coding for all')
print('a in an:', 'a' in 'an')
print('4 == 2 ** 2:', 4 ==   2 ** 2)

print(3 > 2 and 4 > 3)
print(3 > 2 and 4 < 3)
print(3 < 2 and 4 < 3)
print('True and True: ', True and True)
print(3 > 2 or 4 > 3)
print(3 > 2 or 4 < 3)
print(3 < 2 or 4 < 3)
print('True or False:', True or False)
print(not 3 > 2)
print(not True)
print(not False)
print(not not True)
print(not not False)

Age = int(input("Enter your age: "))
weight = float(input("Enter your weight in kg: "))
address = (1 + 2j)

Base = int(input("Enter the base of the triangle: "))
Height = int(input("Enter the height of the triangle: "))
print("The area of the triangle is: ", 0.5 * Base * Height)

side_a = int(input("Enter the length of side a: "))
side_b = int(input("Enter the length of side b: "))
perimeter = side_a + side_b + (side_a ** 2 + side_b ** 2) ** 0.5
area = 0.5 * side_a * side_b
print("The area of the triangle is: ", area)
print("The perimeter of the triangle is: ", perimeter)

circle_radius = int(input("Enter the radius of the circle: "))
circle_area = 3.14 * circle_radius ** 2
circle_circumference = 2 * 3.14 * circle_radius
print("Area of the circle:", circle_area)
print("Circumference of the circle:", circle_circumference)

len_python = len('python')
len_dragon = len('dragon')

print(len_python != len_dragon)

print(('on' in 'python') and ('on' in 'dragon'))

sentence = "I hope this course is not full of jargon."
print('jargon' in sentence)

print(not (('on' in 'python') and ('on' in 'dragon')))

length_str = str(float(len('python')))
print(length_str, type(length_str))

num = int(input("Enter a number: "))
is_even = (num % 2 == 0)
print(is_even)

print((7 // 3) == int(2.7))

print(type('10') == type(10))

print(int(float('9.8')) == 10)

hours = float(input("Enter hours: "))
rate = float(input("Enter rate per hour: "))
weekly_earning = int(hours * rate)

print(f"Your weekly earning is {weekly_earning}")

years = int(input("Enter number of years you have lived: "))
seconds_lived = years * 365 * 24 * 60 * 60

print(f"You have lived for {seconds_lived} seconds.")
for i in range(1, 6):
    print(i, 1, i, i**2, i**3)