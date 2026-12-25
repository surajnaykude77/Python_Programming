##########################################################################
#
#   Q. Write a program which accepts one character and checks whether it
#       is vowel or consonant.
#
##########################################################################

"""
    Input  : a
    Output : Vowel
"""

##########################################################################
#
# Function Name  : ChkVowel
# Input          : Character
# Output         : Boolean
# Description    : Checks whether the given character is vowel or consonant
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkVowel(ch):
    if (ch == 'a') or (ch == 'e') or (ch == 'i') or (ch == 'o') or (ch == 'u'):
        return True
    elif (ch == 'A') or (ch == 'E') or (ch == 'I') or (ch == 'O') or (ch == 'U'):
        return True
    else:
        return False

def main():
    cValue = ""
    bRet = False

    cValue = input("Enter character : ")

    if len(cValue) != 1:
        print("Invalid input")
        return

    if not ((cValue >= 'a' and cValue <= 'z') or (cValue >= 'A' and cValue <= 'Z')):
        print("Not an alphabet")
        return

    bRet = ChkVowel(cValue)

    if bRet == True:
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()