##########################################################################
#
#   Q. Write a program which accepts one number and prints its factors.
#
##########################################################################

"""
    Input  : 12
    Output : 1 2 3 4 6 12
"""

##########################################################################
#
# Function Name  : DisplayFactors
# Input          : Integer
# Output         : None
# Description    : Displays all positive factors of the given number
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayFactors(iNo):
    i = 0

    if iNo == 0:
        print("Invalid input")
        return

    if iNo < 0:
        iNo = -iNo

    for i in range(1, iNo//2 + 1):
        if (iNo % i) == 0:
            print(i,"\t")

    print(iNo)

    print()

def main():
    iValue = 0

    iValue = int(input("Enter number : "))

    DisplayFactors(iValue)

if __name__ == "__main__":
    main()