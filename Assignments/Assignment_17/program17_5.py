##########################################################################
#
#   Q.5 Write a program which accepts one number from user and checks
#       whether number is prime or not.
#
##########################################################################

"""
    Input  : 5
    Output : It is Prime Number
"""

##########################################################################
#
# Function Name  : ChkPrime
# Input          : Integer
# Output         : Boolean
# Description    : Checks whether the given number is prime or not
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True

def main():

    Value = int(input("Enter a number : "))
        
    iRet = ChkPrime(Value)

    if iRet:
        print("It is a Prime number")
    else:
        print("It is not a prime Number")
    
if __name__ == "__main__":
    main()