##########################################################################
#
#   Q. Write a program which contains one function ChkGreater() that
#       accepts two numbers and prints the greater number.
#
##########################################################################

"""
    Input  : 10 20
    Output : 20 is greater
"""

##########################################################################
#
# Function Name  : ChkGreater
# Input          : Integer, Integer
# Output         : None
# Description    : Prints the greater of two given numbers
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1,"is greater")
    elif No2 > No1:
        print(No2,"is greater")
    else:
        print("Both numbers are equal")

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    ChkGreater(Value1, Value2)

if __name__ == "__main__":
    main()