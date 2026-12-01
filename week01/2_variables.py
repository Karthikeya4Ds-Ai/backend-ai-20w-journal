# python practice
first_name = "Karthikeya"
last_name = "Parvathareddy"
full_name = first_name + " " + last_name
country = "India"
city = "Hyderabad"
year = 2004
is_married = False
is_true = True
is_light_on = True
ph_no, age, weight, height = "1234567890", 22, 60, 5.9

print("Full Name:", full_name)
print("Country:", country)
print("City:", city)
print("Age:", age)
print("Year:", year)
print("Is Married:", is_married)
print("Is True:", is_true)
print("Is Light On:", is_light_on)
print("Phone Number:", ph_no)
print("Weight:", weight)
print("Height:", height)

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(ph_no))
print(type(age))
print(type(weight))
print(type(height))

print("The length of first name is:", len(first_name))
print("The length of last name is:", len(last_name))
print("The length of full name is:", len(full_name))
print(len(first_name) == len(last_name))

num_one = 5
num_two = 4
num_total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two

print("Total:", num_total)
print("Difference:", diff)
print("Product:", product)
print("Division:", division)
print("Remainder:", remainder)
print("Exponentiation:", exp)
print("Floor Division:", floor_division)

radius = 30
area_of_circle = 3.14 * radius ** 2
circum_of_circle = 2 * 3.14 * radius

print("Area of Circle:", area_of_circle)
print("Circumference of Circle:", circum_of_circle)

circle_radius = float(input("Enter the radius of the circle: "))
circle_area = 3.14 * circle_radius ** 2
circle_circumference = 2 * 3.14 * circle_radius
print("Area of the circle:", circle_area)
print("Circumference of the circle:", circle_circumference)

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = int(input("Enter your age: "))
print("First Name:", first_name)
print("Last Name:", last_name)
print("Country:", country)
print("Age:", age)

help("keywords")