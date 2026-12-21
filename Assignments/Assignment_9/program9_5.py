##########################################################################
#
#   Q. Write a program which accepts one number and checks whether it
#       is divisible by 3 and 5.
#
##########################################################################

"""
    Input  : 15
    Output : Divisible by 3 and 5
"""

##########################################################################
#
# Function Name  : ChkDivisible
# Input          : Integer
# Output         : Boolean
# Description    : Checks whether a number is divisible by both 3 and 5
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkDivisible(No):

    if (No % 3 == 0) and (No % 5 == 0):
        return True
        
    else:
        return False

def main():
    Value = int(input("Enter number : "))
    Ret = ChkDivisible(Value)

    if Ret == True:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

if __name__ == "__main__":
    main()