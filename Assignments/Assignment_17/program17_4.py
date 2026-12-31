##########################################################################
#
#   Q.4 Write a program which accepts one number from user and returns
#       addition of its factors.
#
##########################################################################

"""
    Input  : 12
    Output : 16    (1 + 2 + 3 + 4 + 6)
"""

##########################################################################
#
# Function Name  : SumFactors
# Input          : Integer
# Output         : Integer
# Description    : Returns addition of proper positive factors of the
#                  given number
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def SumFactors(No):
    sum = 0

    for i in range(1, (No//2)+1, 1):
        if No % i == 0:
            sum = sum + i

    return sum

def main():

    Value = int(input("Enter a number : "))
        
    iRet = SumFactors(Value)

    print("Sum of factors is : ",iRet)
    
if __name__ == "__main__":
    main()