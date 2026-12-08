#Compounding Interest Assignment
#Kush Desai

#start by asking for all variables then do loops then print and format neatly last




# Check Initial Deposit
while True:
    sRawDepositKD = input("What is the Original Deposit (positive value): ")

    try:
        # Try to convert the deposit to a float
        fDepositKD = float(sRawDepositKD)

        if fDepositKD <= 0:
            print("Input must be a positive numeric value")
            continue

        break

    except ValueError:
        print("Input must be a positive numeric value")


# Check Interest Rate
while True:
    sRawInterestKD = input("What is the Interest Rate (positive value): ")

    try:
        # Try to convert the interest rate to a float
        fInterestKD = float(sRawInterestKD)

        if fInterestKD <= 0:
            print("Input must be a positive numeric value")
            continue

        break

    except ValueError:
        print("Input must be a positive numeric value")


# Check Months
while True:
    sRawMonthsKD = input("What is the Number of Months (positive value): ")

    try:
        # Try to convert the number of months to an integer
        iMonthsKD = int(sRawMonthsKD)

        if iMonthsKD <= 0:
            print("Input must be a positive numeric value")
            continue

        break

    except ValueError:
        print("Input must be a positive numeric value")


# Check Goal
while True:
    sRawGoalKD = input("What is the Goal Amount (can enter 0 but not negative): ")

    try:
        # Try to convert the goal to a float
        fGoalKD = float(sRawGoalKD)

        if fGoalKD < 0:
            print("Input must be 0 or greater")
            continue

        break

    except ValueError:
        print("Input must be 0 or greater")


# Keeping this amount so i can use it for my second loop
fOriginalDepositKD = fDepositKD

# Convert the annual interest rate to a monthly interest rate
fInterestKD = fInterestKD / 100
fMonthlyInterestKD = fInterestKD / 12


# Creating Counter for while loop
iMonthNumberKD = 1

while iMonthsKD > 0:
    
    fEarnedInterestKD = fDepositKD * fMonthlyInterestKD

    # Add interest
    fDepositKD = fDepositKD + fEarnedInterestKD

    
    print(f"Month: {iMonthNumberKD:2}   Account Balance is: $ {fDepositKD:,.2f}")

    # making sure counter goes down
    iMonthsKD -= 1
    iMonthNumberKD += 1


# Second Loop: Calculate how many months it takes to reach the goal
iMonthsToGoalKD = 0

while fOriginalDepositKD < fGoalKD:
    #getting the interest
    fEarnedInterestKD = fOriginalDepositKD * fMonthlyInterestKD

    # compounding it 
    fOriginalDepositKD = fOriginalDepositKD + fEarnedInterestKD

    # Counter for the months it takes
    iMonthsToGoalKD += 1


# simple display
print(f"It will take: {iMonthsToGoalKD:3,} months to reach the goal of $ {fGoalKD:,.2f}")
