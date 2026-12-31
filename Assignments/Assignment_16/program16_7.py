##########################################################################
#
#   Q.7 Write a program which contains one function that accept one
#       number from user and returns true if number is divisible by 5
#       otherwise return false.
#
##########################################################################

"""
    Input  : 8
    Output : False

    Input  : 25
    Output : True
"""

##########################################################################
#
# Function Name  : ChkDivisibleBy5
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if the given number is divisible by 5
#                  otherwise False
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkDivisibleBy5(No):

    if No % 5 == 0:
        return True
    else :
        return False
def main():

    Value = int(input("Enter the number : "))
    
    iRet = ChkDivisibleBy5(Value)

    print(iRet)

if __name__ == "__main__":
    main()