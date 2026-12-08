# Name: Kush Desai
# Assignment: Paint Job Estimator

# Reflection:
# 1. Share what you liked about this assignment?
# I liked learning how to break a large program down into smaller, reusable functions. I also liked that once I got into the flow of the functions everything was kind of rinse and repeat.
#
# 2. Share what you struggled with?
# I struggled a bit with the printing the cost because there are so many parameters I needed to have and its hard to keep track of all of those parameters. 
#
# 3. Explain in your own words what a function is and how to code and use one?
# A function is a block of code that is broken down to complete a certain task so we can break bigger problems into smaller ones.
# To use one you have to start by writing def and then use proper syntax and indentation to write the code under it that the function will perform. 
#
# 4. In your own words share 2 reasons why you should code functions:
# 1. It makes code reusable so you don't have to rewrite the same logic multiple times.
# 2. It organizes the code, making it much easier to debug and maintain and see.

import math

def main():
    sStateKD = input("What state is this job taking place in? ")
    sNameKD = input("Please enter your last name ")
    
    fWallLengthKD = getFloatInput("Enter Wall Length: ")
    fPaintPriceKD = getFloatInput("Enter the paint cost: ")
    fFeetPerGallonKD = getFloatInput("Enter the feet per gallon: ")
    fLaborHoursPerGallonKD = getFloatInput("Enter how many hours of labor it will take: ")
    fLaborWageKD = getFloatInput("Please enter the hourly wage: ")
    
    iTotalGallonsKD = getGallonsofPaint(fWallLengthKD, fFeetPerGallonKD)
    fHoursNeededKD = getLaborHours(fLaborHoursPerGallonKD, iTotalGallonsKD)
    fPaintCostKD = getPaintCost(iTotalGallonsKD, fPaintPriceKD)
    fLaborCostKD = getLaborCost(fHoursNeededKD, fLaborWageKD)
    fSubtotalKD = fPaintCostKD + fLaborCostKD
    fSalesTaxKD = getSalesTax(fPaintCostKD, fLaborCostKD, sStateKD)
    fTotalCostKD = fSubtotalKD + fSalesTaxKD
    
    showCostEstimate(sNameKD, sStateKD, fWallLengthKD, iTotalGallonsKD, fPaintCostKD, fHoursNeededKD, fLaborCostKD, fSubtotalKD, fSalesTaxKD, fTotalCostKD)
    
def getFloatInput(prompt):
    while True:
        userinfo = input(prompt)
        try:
            actual_userinfo = float(userinfo)

            if actual_userinfo <= 0:
                print("Input must be a positive numeric value")
                continue
            
            break

        except ValueError:
            print("Input must be a positive numeric value")
            
    return actual_userinfo

def getGallonsofPaint(sqft, fpg):
    gallons = math.ceil(sqft / fpg)
    return gallons

def getLaborHours(labor, gals):
    hours = labor * gals
    return hours

def getPaintCost(gals, price): 
    paint_cost = gals * price
    return paint_cost 

def getLaborCost(hours, charge):
    labor_price = hours * charge
    return labor_price

def getSalesTax(pc, lc, location):
    if location == "CT" or location == "VT":
        tax_rate = 0.06
    elif location == "MA":
        tax_rate = 0.0625
    elif location == "ME":
        tax_rate = 0.085
    elif location == "RI":
        tax_rate = 0.07
    
    else: 
        tax_rate = 0.0
        
    sales_tax = (pc + lc) * tax_rate
    return sales_tax

def showCostEstimate(name, state, wall_length, total_gallons, paint_costing, hours_needed, labor_cost, sales, tax, total_cost):
    print("\n------ PAINT JOB COST ESTIMATE ------")
    print("Customer Name:", name)
    print("State:", state)

    print("\nJOB INFORMATION")
    print("Wall Length:", wall_length, "square feet")
    print("Gallons of Paint Needed:", total_gallons)
    print("Labor Hours Needed:", hours_needed)

    print("\nCOST BREAKDOWN")
    print(f"Paint Cost: ${paint_costing:.2f}")
    print(f"Labor Cost: ${labor_cost:.2f}")
    print(f"Subtotal: ${sales:.2f}")
    print(f"Sales Tax: ${tax:.2f}")

    print("-------------------------------------")
    print(f"TOTAL COST: ${total_cost:.2f}")


main()
