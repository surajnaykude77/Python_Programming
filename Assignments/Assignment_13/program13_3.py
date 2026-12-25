##########################################################################
#
#   Q. Write a program which accepts one number and checks whether it is
#       perfect number or not.
#
##########################################################################

"""
    Input  : 6
    Output : Perfect Number
"""

##########################################################################
#
# Function Name  : ChkPerfect
# Input          : Integer
# Output         : Boolean
# Description    : Checks whether the given number is perfect or not
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkPerfect(iNo):
    i = 0
    iSum = 0

    if iNo <= 0:
        return False

    for i in range(1, iNo):
        if (iNo % i) == 0:
            iSum = iSum + i

    if iSum == iNo:
        return True
    else:
        return False

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter number : "))

    bRet = ChkPerfect(iValue)

    if bRet == True:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()