# conditional statements
'''age = int(input("Enter your age"))
if(age >= 18):
 print("Can vote & apply for lincense", age)

age = int(input("Enter your age"))
if(True):
 print("can vote",age)
 print("can drive",age)'''

# Traffic light
'''light="pink"
if(light=="red"):
 print("stop")
elif(light=="green"):
 print("go")
elif(light=="yellow"):
 print("start")
else:
 print("Light is broken")

#results
marks=int(input("Enter syudent marks: "))
if(marks> 90):
	grade ="A"
elif(marks >= 80 and marks <90 ):
	grade ="B"
elif(marks >= 70 and marks <80):
	grade="C"
else:
	grade="D"
print("Grade of the student->",grade)

# Nesting
age =int(input("Enter your age: "))
if(age >=18):
	if(age >=80):
		print("cannot drive",age) 
	else:
		print("can drive",age)

# Lets Practice
# WAP to check if a number entered by the user is odd or even.
num =int(input("Enter your no: "))
rem = num%2
if(rem == 0):
 print("Even Number: ", rem)
else:
 print("Odd number: ", rem)

# WAP to find the greatest of 3 numbers entered by the user.
a = int(input("Enter first: "))
b = int(input("Enter second: "))
c = int(input("Enter third: "))
if(a>=b and a>=c):
 print("First number is largest ",a)
elif(b>=a and b>=c):
 print("second number is largest ",b)
else:
 print("Third number is largest ",c)'''


# Wap to check if a number is a multiple of 7 or not.
num= int(input("Enter your no. "))
rem= num%7
if(rem ==0):
	print(" multiple of 7 ",rem)
else:
	print(" not a multiple ",rem) 






























