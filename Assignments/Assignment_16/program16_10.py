##########################################################################
#
#   Q.10 Write a program which accept name from user and display length
#        of its name.
#
##########################################################################

"""
    Input  : Marvellous
    Output : 10
"""

##########################################################################
#
# Function Name  : DisplayLength
# Input          : String
# Output         : None
# Description    : Accepts a name from user and displays its length
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayLength(Name):
    length = 0

    length = len((Name))

    return length
    
def main():

    Name = input("Enter the name : ")
    
    iRet = DisplayLength(Name)

    print("Length of name is : ",iRet)

    
if __name__ == "__main__":
    main()