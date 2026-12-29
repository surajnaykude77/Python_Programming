##########################################################################
#
#   Q.5 Write a lambda function which accepts one number and returns True
#       if number is even otherwise False.
#
##########################################################################

"""
    Input  : 8
    Output : True
"""

##########################################################################
#
# Function Name  : ChkEven
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if the number is even otherwise False
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

ChkEven = lambda No : (No % 2 == 0)

def main():

    Value = int(input("enter the number : "))

    if(Value < 0):
        Value = -Value

    iRet = ChkEven(Value)

    print(iRet)


if __name__ == "__main__":
    main()