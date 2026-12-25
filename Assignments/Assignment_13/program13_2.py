##########################################################################
#
#   Q. Write a program which accepts radius of circle and prints area of
#       circle.
#
##########################################################################

"""
    Input  : 5
    Output : Area of circle is : 78.5
"""

##########################################################################
#
# Function Name  : AreaOfCircle
# Input          : Float
# Output         : Float
# Description    : Returns area of circle using radius
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def AreaOfCircle(fRadius):
    fPi = 3.14
    fArea = 0.0
    fArea = fPi * fRadius * fRadius
    return fArea

def main():
    fRadius = 0.0
    fRet = 0.0

    fRadius = float(input("Enter radius of circle : "))

    if fRadius <= 0.0:
        print("Invalid input")
        return

    fRet = AreaOfCircle(fRadius)

    print("Area of circle is :", fRet)

if __name__ == "__main__":
    main()