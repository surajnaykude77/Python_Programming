##########################################################################
#
#   Q. Write a program which accepts one number and checks whether it is
#       prime or not.
#
##########################################################################

"""
    Input  : 11
    Output : Prime Number
"""

##########################################################################
#
# Function Name  : ChkPrime
# Input          : Integer
# Output         : Boolean
# Description    : Checks whether the given number is prime or not
# Date           : 24/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkPrime(No):


    if No <= 1:
        return False

    bFlag = True
    
    
    for i in range(2,(No // 2)+1,1):
        if(No % i == 0):
            bFlag = False
            break

    return bFlag
            

def main():

    bRet = False
    Value = int(input("Enter the Number :\n"))

    bRet = ChkPrime(Value)

    if bRet == True:
        print("It is prime number")

    else:
        print("It is not prime number")

if __name__ == "__main__":
    main()