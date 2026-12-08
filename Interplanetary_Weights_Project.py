#Name: Kush Desai
#Assignment: Interplanetary Weights

#Formula weight = earthweight * surface gravity

#declaring named constants ALL CAPS 
MERCURY =.38
VENUS =.91
MOON = .165
MARS = .38
JUPITER = 2.34
SATURN = .93
URANUS = .92
NEPTUNE = 1.12
PLUTO = .066

#Ask for name and earth weight
#Mult earth weight by each Surface Gravity factor #9 Statements
#assign them new Vars
#sNameKD all data types must have this
sNameKD = input("What is your name: ")
fWeightKD = float(input("What is your weight on Earth: "))
#creating new variables for the new planet's weight
fMerKD = fWeightKD * MERCURY
fVenKD = fWeightKD * VENUS
fMoonKD = fWeightKD * MOON
fMarsKD = fWeightKD * MARS
fJupKD = fWeightKD * JUPITER 
fSatKD = fWeightKD * SATURN 
fUraKD = fWeightKD * URANUS
fNepKD = fWeightKD * NEPTUNE
fPluKD = fWeightKD * PLUTO 
#printing all the information
print(f"{sNameKD} here are your weights on our Solar System's planets: ")
print(f"{'Weight on Mercury:':20}{fMerKD:10.2f}")
print(f"{'Weight on Venus:':20}{fVenKD:10.2f}")
print(f"{'Weight on our Moon:':20}{fMoonKD:10.2f}")
print(f"{'Weight on Mars:':20}{fMarsKD:10.2f}")
print(f"{'Weight on Jupiter:':20}{fJupKD:10.2f}")
print(f"{'Weight on Saturn:':20}{fSatKD:10.2f}")
print(f"{'Weight on Uranus:':20}{fUraKD:10.2f}")
print(f"{'Weight on Neptune:':20}{fNepKD:10.2f}")
print(f"{'Weight on Pluto:':20}{fPluKD:10.2f}")

#Reflection: 
#What I liked: I liked doing my first ever python project and the satisfaction of seeing it run and I thought this was a cool fun calculator to create.
#What I struggled with: I mainly struggled learning the python syntax as well as the fStrings and the formating
#How I used Python Formating: Python makes this formating much easier then other languages because the fStrings make it easy to add spaces and round decimals.
#The 10 tells python to add ten spaces before the number and the .2 tells it to round to only 2 decimal places. I also made all the string print lines take up 20 spaces that way all the number outputs line up properly. 

#What I learned: I learned how to use fStrings. I learned proper ways to declare variables by putting s or f depending the variable type. I learned the proper way to write constants. 


