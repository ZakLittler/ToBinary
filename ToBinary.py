#   To Binary
#   Zak Littler
#   14/10/25
#   OCR AS Computer Science

#

#   - Imports -

import math


#   - Constants -




#   - Global Variables -




#   - Sub-Programs -

def toBinary(num):
    binary = ""
    while num > 1:
        binary = (binary + str(math.floor(num % 2)))

        num = num/2

    return int(binary)


#   - Main Program -

try:
    num = int(input("Enter a number between 1 - 255: "))

    while num < 1 or num > 255:
        print("Invalid input, must be between 1 and 255. Try again.")
        num = int(input("Enter another number between 1 - 255: "))

    else:
        print("Binary: ", str(toBinary(num)))

except Exception as e:
    print("Error Occured", e)
