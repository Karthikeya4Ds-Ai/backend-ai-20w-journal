''' Write a program that reads the rank of a student R and checks if R is less than 10.
Print HONOR STUDENT if R is less than 10. Otherwise, print NORMAL STUDENT.'''

a = int(input())
if a < 10:
    print("HONOR STUDENT")
else:
    print("NORMAL STUDENT")

'''Write a program that reads two numbers A and B and checks if the sum of A is less than 10.
Print the sum of A and B if the sum is less than 10. Otherwise, print the product of A and B'''

a = int(input())
b = int(input())
if a+b <10:
    print(a+b)
else:
    print(a*b)

'''Write a program that reads three numbers A, B, and C, and checks if the difference between any two numbers (A - B, B - C and C - A) is always less than 25.

Print Difference is less than 25 if the difference between any two numbers (A - B, B - C and C - A) is always less than 25. Otherwise, print Difference is not less than 25.'''

a = int(input())
b = int(input())
c = int(input())
if (a-b < 25) and (b-c < 25) and (c-a < 25) :
    print("Difference is less than 25")
else:
    print("Difference is not less than 25")

'''Write a program that reads three sides A, B, and C of a triangle and checks if the sum of any two sides of the triangle is always greater than the third side.

Print It's a Triangle if the sum of any two sides of the triangle is always greater than the third side. Otherwise, print It's not a Triangle.'''

a = int(input())
b = int(input())
c = int(input())
if (a + b > c) and (b + c > a) and (c + a >b):
    print("It's a Triangle")
else:
    print("It's not a Triangle")

'''Write a program that reads two numbers A and B and checks if any of the given numbers is between 40 and 140.

Print Between 40 and 140: Yes if any of the given numbers is between 40 and 140. Otherwise, print Between 40 and 140: No.'''

a = int(input())
b = int(input())
c = a > 40 and a < 140
d = b > 40 and b < 140
if c or d:
    print("Between 40 and 140: Yes")
else:
    print("Between 40 and 140: No")


'''Write a program that reads three numbers A, B, and C and prints the greatest among the three numbers.'''
a = int(input())
b = int(input())
c = int(input())
if ( a > b):
    greatest_number = a
else:
    greatest_number = b
if (c > greatest_number):
    greatest_number = c

print(greatest_number)

'''Question: Equal Numbers
Write a program to check if the given two numbers are equal.'''
a = int(input())
b = int(input())
if a ==b:
    print("Equal")
else:
    print("Not Equal")

'''In this coding question, you need to write a program that prints the relation between two numbers, X and Y. The program should print X < Y if X is less than Y, otherwise, it should print X >= Y.'''
X = int(input())
Y = int(input())
if X < Y:
    print("X < Y")
else:
    print("X >= Y")

'''In this coding question, you need to write a program that reads a number and checks if the given number is zero, positive, or negative. The program should print "Zero" if the given number is equal to 0, "Positive" if the given number is greater than 0, and "Negative" if the given number is less than 0.'''
number = int(input())
if number == 0:
    print("Zero")
elif number > 0:
    print("Positive")
else:
    print("Negative")

'''Write a program that reads the student's marks as input and prints PASS or FAIL. If the student has scored more than 50, print PASS. In all other cases print FAIL.

'''
marks = int(input())
if marks > 50:
    print("PASS")
else:
    print("FAIL")
