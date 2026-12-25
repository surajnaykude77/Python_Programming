##########################################################################
#
#   Q. Write a program which accepts one number and prints binary
#       equivalent.
#
##########################################################################

"""
    Input  : 10
    Output : Binary equivalent is : 1010
"""

##########################################################################
#
# Function Name  : DisplayBinary
# Input          : Integer
# Output         : None
# Description    : Prints binary equivalent of the given integer
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayBinary(iNo):
    iDigit = 0
    iPlace = 1
    iBinary = 0

    if iNo == 0:
        print("Binary equivalent is : 0")
        return

    if iNo < 0:
        iNo = -iNo
        print("Binary equivalent is : -", end="")
    else:
        print("Binary equivalent is : ", end="")

    while iNo != 0:
        iDigit = iNo % 2
        iBinary = iBinary + (iDigit * iPlace)
        iPlace = iPlace * 10
        iNo = iNo // 2

    print(iBinary)

def main():
    iValue = 0

    iValue = int(input("Enter number : "))

    DisplayBinary(iValue)

if __name__ == "__main__":
    main()