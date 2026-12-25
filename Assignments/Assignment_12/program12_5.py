##########################################################################
#
#   Q. Write a program which accepts one number and prints that many
#       numbers in reverse order.
#
##########################################################################

"""
    Input  : 5
    Output : 5 4 3 2 1
"""

##########################################################################
#
# Function Name  : DisplayReverse
# Input          : Integer
# Output         : None
# Description    : Displays numbers from the given number down to 1
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayReverse(iNo):
    i = 0

    if iNo <= 0:
        print("Invalid input")
        return

    for i in range(iNo, 0, -1):
        print(i,"\t")

    print()

def main():
    iValue = 0

    iValue = int(input("Enter number : "))

    DisplayReverse(iValue)

if __name__ == "__main__":
    main()