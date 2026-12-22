##########################################################################
#
#   Q. Write a program which accepts one number and prints sum of first
#       N natural numbers.
#
##########################################################################

"""
    Input  : 5
    Output : 15
"""

##########################################################################
#
# Function Name  : SumNatural
# Input          : Integer
# Output         : Integer
# Description    : Returns sum of first N natural numbers
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def SumNatural(No):
    Total = 0

    for i in range(1, No + 1):
        Total = Total + i

    return Total

def main():
    Value = int(input("Enter number : "))

    if Value < 0:
        print("Invalid number")
        return

    Ret = SumNatural(Value)
    print("Sum of first",Value, "natural numbers is :",Ret)

if __name__ == "__main__":
    main()