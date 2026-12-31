##########################################################################
#
#   Q.3 Write a program which accepts one number from user and returns
#       its factorial.
#
##########################################################################

"""
    Input  : 5
    Output : 120
"""

##########################################################################
#
# Function Name  : Factorial
# Input          : Integer
# Output         : Integer
# Description    : Returns factorial of the given number
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Factorial(No):
    result = 1
    for i in range(1,No+1,1):
        result = result * i

    return result

def main():

    Value = int(input("Enter a number : "))

    if Value < 0:
        Value = -Value
        
    iRet = Factorial(Value)

    print("Factorial is : ",iRet)
    
if __name__ == "__main__":
    main()