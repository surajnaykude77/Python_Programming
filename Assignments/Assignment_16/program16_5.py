##########################################################################
#
#   Q.5 Write a program which display 10 to 1 on screen.
#
##########################################################################

"""
    Output : 10  9  8  7  6  5  4  3  2  1
"""

##########################################################################
#
# Function Name  : DisplayReverse
# Input          : None
# Output         : None
# Description    : Displays numbers from 10 to 1 on screen
# Date           : 30/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayReverse():

    for i in range(10,0,-1):
        print(i)

def main():
    
    DisplayReverse()

if __name__ == "__main__":
    main()