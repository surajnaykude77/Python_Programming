##########################################################################
#
#   Q.4 Write a lambda function which accepts two numbers and returns
#       minimum number.
#
##########################################################################

"""
    Input  : 10, 25
    Output : 10
"""

##########################################################################
#
# Function Name  : Minimum
# Input          : Integer, Integer
# Output         : Integer
# Description    : Accepts two numbers and returns the minimum number
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Minimum = lambda No1, No2 : (No1 < No2)

def main():

    Value1 = int(input("enter the first number : "))
    Value2 = int(input("enter the second number : "))

    if(Value1 == Value2):
        print("Both numbers are equal")
        return

    iRet = Minimum(Value1,Value2)

    if(iRet):
        print(Value1,"is Minimum number")

    else:
        print(Value2,"is Minimum number")


if __name__ == "__main__":
    main()