#Kush Desai
#Temperature Converter Assignmemt 

#Start with Welcome Statment 
print("This is Kush's temperature converter")
#Create Vars
fTempKD = float(input("Enter a temperature: "))
sMeaKD = input("Is the temp F for Fahrenheit or C for Celsius?")
 
#Start if/else and elifs nest as I go
if (sMeaKD == "f" or sMeaKD == "F"): 
	if (fTempKD > 212):
		print("Temp can not be > 212") 
	else:
		print(f"The Celsius equivalent is: {(5.0 / 9.0  * (fTempKD -32)):.1f}")
elif sMeaKD == "c" or sMeaKD == "C":
	if fTempKD > 100 :
		print("Temp can not be > 100")
	else: 
		print(f"The Fahrenheit equivalent is: {((9.0 / 5.0 ) * fTempKD +32):.1f}")
else:
	print("You must enter a F or C")

	
		
#Reflection: 
# What did you like about this assignment?
#I liked the practice of nesting and elifs, because I needed a refresher on those. 
# What did you struggle with?
#I struggled with Syntax and I origanlly had a PMDAS error.
# What is the difference between if/else and if/elif/else?
# Which one did you use in this assignment and why?
#I used all 3 in this assignment to make it efficent and less lines of code by nesting all 3. I could have done this with out elifs but that woulda been much more useless work.
#Also else if only works for two conditions so by using elifs you can check multiple things which is why they where such a big part of this assignment. 
# List three things you learned from this assignment:
# 1. How to properly indent nested if/else statements 
# 2. How to properly write out math equations in python
# 3. How to properly right conditions in python. 
