##########################################################################
#
#   Q.1 Write a Python program which calls all the functions from
#       Arithmetic module by accepting the parameters from user.
#
##########################################################################

"""
    Input  : 10, 5
    Output : Addition       : 15
             Subtraction    : 5
             Multiplication : 50
             Division       : 2.0
"""

##########################################################################
#
# Function Name  : main
# Input          : None
# Output         : None
# Description    : Accepts two numbers from user and calls Add(), Sub(),
#                  Mult(), and Div() from Arithmetic module
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################
from Arithmetic import *

def main():
    Value1= int(input("Enter first Number : "))
    Value2= int(input("Enter second Number : "))

    iRet = Addition(Value1,Value2)
    print("Addition is : ",iRet)

    iRet = Subtraction(Value1,Value2)
    print("Subtraction is : ",iRet)

    iRet = Division(Value1,Value2)
    print("Division is : ",iRet)

    iRet = Multiplication(Value1,Value2)
    print("Multiplication is : ",iRet)

if __name__ == "__main__":
    main()