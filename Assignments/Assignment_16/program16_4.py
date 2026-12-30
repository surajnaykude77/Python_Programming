##########################################################################
#
#   Q.4 Write a program which display 5 times Marvellous on screen.
#
##########################################################################

"""
    Output : Marvellous
             Marvellous
             Marvellous
             Marvellous
             Marvellous
"""

##########################################################################
#
# Function Name  : Display
# Input          : None
# Output         : None
# Description    : Displays "Marvellous" 5 times on screen
# Date           : 30/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Display():

    for i in range(1,6,1):
        print(i," Marvellous")

def main():
    
    Display()

if __name__ == "__main__":
    main()