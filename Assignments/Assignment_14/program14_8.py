##########################################################################
#
#   Q.8 Write a lambda function which accepts two numbers and returns
#       addition.
#
##########################################################################

"""
    Input  : 10, 20
    Output : 30
"""

##########################################################################
#
# Function Name  : Addition
# Input          : Integer, Integer
# Output         : Integer
# Description    : Accepts two numbers and returns their addition using
#                  a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Addition = lambda No1, No2 : (No1 + No2)

def main():

    Value1 = int(input("enter the first number : "))
    Value2 = int(input("enter the second number : "))

    iRet = Addition(Value1,Value2)

    print("Addition is :",iRet)


if __name__ == "__main__":
    main()