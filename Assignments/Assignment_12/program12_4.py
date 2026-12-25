##########################################################################
#
#   Q. Write a program which accepts one number and prints that many
#       numbers starting from 1.
#
##########################################################################

"""
    Input  : 5
    Output : 1 2 3 4 5
"""

##########################################################################
#
# Function Name  : Display
# Input          : Integer
# Output         : None
# Description    : Displays numbers from 1 to the given number
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Display(iNo):
    i = 0

    if iNo <= 0:
        print("Invalid input")
        return

    for i in range(1, iNo + 1):
        print(i,"\t")

    print()

def main():
    iValue = 0

    iValue = int(input("Enter number : "))

    Display(iValue)

if __name__ == "__main__":
    main()