##########################################################################
#
#   Q. Write a program which accepts one number and checks whether it is
#       palindrome or not.
#
##########################################################################

"""
    Input  : 121
    Output : Palindrome
"""

##########################################################################
#
# Function Name  : ChkPalindrome
# Input          : Integer
# Output         : Boolean
# Description    : Checks whether the given number is palindrome or not
# Date           : 24/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkPalindrome(No):
    Temp = No
    Digit = 0
    Rev = 0

    if No < 0:
        return False

    while Temp != 0:
        Digit = Temp % 10
        Rev = (Rev * 10) + Digit
        Temp = Temp // 10

    if Rev == No:
        return True
    else:
        return False

def main():
    Value = int(input("Enter number : "))

    Ret = ChkPalindrome(Value)

    if Ret == True:
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()