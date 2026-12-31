##########################################################################
#
#   Q.6 Write a program which accept number from user and check whether
#       that number is positive or negative or zero.
#
##########################################################################

"""
    Input  : 11
    Output : Positive Number

    Input  : -8
    Output : Negative Number

    Input  : 0
    Output : Zero
"""

##########################################################################
#
# Function Name  : ChkNumber
# Input          : Integer
# Output         : None
# Description    : Checks whether the given number is positive, negative,
#                  or zero and displays the result
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkNumber(No):

    if No > 0:
        return True
    else :
        return False
def main():

    Value = int(input("Enter the number : "))

    if Value == 0:
        print("Zero")
        return
    
    iRet = ChkNumber(Value)

    if iRet:
        print("Positive")

    else:
        print("Negative")

if __name__ == "__main__":
    main()