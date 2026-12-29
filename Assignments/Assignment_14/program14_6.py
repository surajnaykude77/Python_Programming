##########################################################################
#
#   Q.6 Write a lambda function which accepts one number and returns True
#       if number is odd otherwise False.
#
##########################################################################

"""
    Input  : 7
    Output : True
"""

##########################################################################
#
# Function Name  : ChkOdd
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if the number is odd otherwise False
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

ChkOdd = lambda No : (No % 2 != 0)

def main():

    Value = int(input("enter the number : "))

    if(Value < 0):
        Value = -Value

    iRet = ChkOdd(Value)

    print(iRet)


if __name__ == "__main__":
    main()