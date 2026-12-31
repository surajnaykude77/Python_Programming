##########################################################################
#
#   Q.5 User defined module named as MarvellousNum containing ChkPrime()
#       function to check whether a given number is prime or not.
#
##########################################################################

##########################################################################
#
# Function Name  : ChkPrime
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if the given number is prime, otherwise
#                  returns False
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkPrime(No):
    if No <= 1:
        return False

    for i in range(2, (No // 2) + 1):
        if No % i == 0:
            return False

    return True