##########################################################################
#
#   Q.3 Write a lambda function which accepts two numbers and returns
#       maximum number.
#
##########################################################################

"""
    Input  : 10, 25
    Output : 25
"""

##########################################################################
#
# Function Name  : Maximum
# Input          : Integer, Integer
# Output         : Integer
# Description    : Accepts two numbers and returns the maximum number
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Maximum = lambda No1, No2 : (No1 > No2)

def main():

    Value1 = int(input("enter the first number : "))
    Value2 = int(input("enter the second number : "))

    if(Value1 == Value2):
        print("Both numbers are equal")
        return

    iRet = Maximum(Value1,Value2)

    if(iRet):
        print(Value1,"is maximun number")

    else:
        print(Value2,"is maximun number")


if __name__ == "__main__":
    main()