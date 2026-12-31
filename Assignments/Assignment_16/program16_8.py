##########################################################################
#
#   Q.8 Write a program which accept number from user and print that
#       number of "*" on screen.
#
##########################################################################

"""
    Input  : 5
    Output : *  *  *  *  *
"""

##########################################################################
#
# Function Name  : DisplayStars
# Input          : Integer
# Output         : None
# Description    : Prints the given number of "*" symbols on screen
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayStars(No):

    for i in range(1,No+1,1):
        print("*",end="  ")
    
def main():

    Value = int(input("Enter the number : "))

    if Value < 0:
        Value = -Value
    
    DisplayStars(Value)

    
if __name__ == "__main__":
    main()