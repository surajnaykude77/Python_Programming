##########################################################################
#
#   Q.9 Write a program which display first 10 even numbers on screen.
#
##########################################################################

"""
    Output : 2  4  6  8  10  12  14  16  18  20
"""

##########################################################################
#
# Function Name  : DisplayEven
# Input          : None
# Output         : None
# Description    : Displays the first 10 even numbers on screen
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayEven(No):

    for i in range(1,No+1,1):
        if i % 2 == 0:
            print(i,end="  ")
    
def main():

    Value = 20
    
    DisplayEven(Value)

    
if __name__ == "__main__":
    main()