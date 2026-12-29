##########################################################################
#
#   Q.7 Write a lambda function which accepts one number and returns True
#       if divisible by 5.
#
##########################################################################

"""
    Input  : 25
    Output : True
"""

##########################################################################
#
# Function Name  : ChkDivisibleBy5
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if the number is divisible by 5 otherwise
#                  False using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

ChkDivisibleBy5 = lambda No : (No % 5 == 0)

def main():

    Value = int(input("enter the number : "))

    if(Value < 0):
        Value = -Value

    iRet = ChkDivisibleBy5(Value)

    print(iRet)


if __name__ == "__main__":
    main()