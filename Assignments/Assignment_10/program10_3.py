##########################################################################
#
#   Q. Write a program which accepts one number and prints factorial of
#       that number.
#
##########################################################################

"""
    Input  : 5
    Output : 120
"""

##########################################################################
#
# Function Name  : Factorial
# Input          : Integer
# Output         : Integer
# Description    : Returns factorial of the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact

def main():
    Value = int(input("Enter number : "))

    if Value < 0:
        print("Invalid number")
        return

    Ret = Factorial(Value)
    print("Factorial is : ",Ret)

if __name__ == "__main__":
    main()