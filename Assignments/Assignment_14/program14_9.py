##########################################################################
#
#   Q.9 Write a lambda function which accepts two numbers and returns
#       multiplication.
#
##########################################################################

"""
    Input  : 6, 4
    Output : 24
"""

##########################################################################
#
# Function Name  : Multiplication
# Input          : Integer, Integer
# Output         : Integer
# Description    : Accepts two numbers and returns their multiplication
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Multiplication = lambda No1, No2 : (No1 * No2)

def main():

    Value1 = int(input("enter the first number : "))
    Value2 = int(input("enter the second number : "))

    iRet = Multiplication(Value1,Value2)

    print("Multiplication is :",iRet)


if __name__ == "__main__":
    main()