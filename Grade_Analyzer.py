# Name: Kush Desai
# Assignment: Grade Analyzer
# Reflection: 
# Share what did you liked about this assignment?
# I liked this assignment because it was a little more challenging and longer then the previous ones and made me think more. 

# Share what you struggled with?
# I struggled with syntax and some logic errors when trying to find the lowest score. Everything else was straight forward. I also struggle mixing up my variables. 
#I am not a big fan of the way we have to set up variables. I was always used to naming them whatever I wanted and adding my intials and an f or s at the begining confuses me and adds more time to my typing and makes it worse for me to visually see and do things. 
#Share how you figured out to the drop the lowest grade and how many if statements
# I figured out because there is 4 tests I would need a total of 16 comparisons because 4x4 is 16 and I am comparing them to each other. I used 3 elifs to compare the first 3 test scores to find out which one is acctually the lowest, then for the 4th one because I already went through the first 3 so I just did else. Then because the variable did not change through the previous ones I just used an f string to type the output.

# Share 3 things you learned on this assignment:
# I learned how to use the exit command and how it works
#I learned how to filter a lot of conditions and items.
# I learned how to structure multi step problems and conditions.

# Ask basic info about the test scores and name
sNameKD = input("Name of person that we are calculating the grades for: ")
iT1KD = int(input("Test 1: "))
iT2KD = int(input("Test 2: "))
iT3KD = int(input("Test 3: "))
iT4KD = int(input("Test 4: "))

sGradeKD = ""  # making my letter grade var

# First makes sure there is no negative grades. 
if (iT1KD < 0 or iT2KD < 0 or iT3KD < 0 or iT4KD < 0):
    print("Test scores must be greater than 0")
    exit()
    
# Ask user if they want to drop grade
sDropKD = input("Do you wish to Drop the Lowest Grade Y or N? ").upper()

# Droping the lowest test score formulas. 
if sDropKD == "Y":
    if (iT1KD <= iT2KD and iT1KD <= iT3KD and iT1KD <= iT4KD):
        fAvgKD = (iT2KD + iT3KD + iT4KD) / 3
    elif (iT2KD <= iT1KD and iT2KD <= iT3KD and iT2KD <= iT4KD):
        fAvgKD = (iT1KD + iT3KD + iT4KD) / 3 
    elif (iT3KD <= iT1KD and iT3KD <= iT2KD and iT3KD <= iT4KD):  
        fAvgKD = (iT1KD + iT2KD + iT4KD) / 3                     
    else:
        fAvgKD = (iT1KD + iT2KD + iT3KD) / 3

elif sDropKD == "N":
    fAvgKD = (iT1KD + iT2KD + iT3KD + iT4KD) / 4  

# Exiting out if they do not enter the right stuff. 
else:
    print("Enter Y or N to Drop the Lowest Grade.")
    exit()

# Converting numbers into the letter grades starting at highest to do it right. 
if fAvgKD >= 97.0:
    sGradeKD = "A+"
elif fAvgKD >= 94.0:
    sGradeKD = "A"
elif fAvgKD >= 90.0:
    sGradeKD = "A-"
elif fAvgKD >= 87.0:
    sGradeKD = "B+"
elif fAvgKD >= 84.0:
    sGradeKD = "B"
elif fAvgKD >= 80.0:
    sGradeKD = "B-"
elif fAvgKD >= 77.0:
    sGradeKD = "C+"
elif fAvgKD >= 74.0:
    sGradeKD = "C"
elif fAvgKD >= 70.0:
    sGradeKD = "C"
elif fAvgKD >= 67.0:
    sGradeKD = "D+"
elif fAvgKD >= 64.0:
    sGradeKD = "D"
elif fAvgKD >= 60.0:
    sGradeKD = "D-"
else:
    sGradeKD = "F"

# last printing steps
print(f"{sNameKD} test average is: {fAvgKD:.1f}")
print(f"Letter Grade for the test is: {sGradeKD}")
