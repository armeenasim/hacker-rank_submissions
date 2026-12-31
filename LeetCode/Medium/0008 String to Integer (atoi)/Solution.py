class Solution:
    def myAtoi(self, s: str) -> int:
        #1 ignore any leading whitespaces
        position = 0
        while position < len(s) and s[position] == " ":
            position += 1

        #2 determining signedness 
        sign = 1
        while s[position] == "-" or s[position] == "+":
            if s[position] == "-":
                sign *= -1
                position += 1
            else:
                sign = 1
                position +=1
        
        #3 reading actual digits/ number
        number= 0
        while position < len(s) and s[position].isdigit():
            number = number * 10 + int(s[position])
            position += 1

        #applying sign
        final = number * sign


        #4 apply rounding and range
        if final > 2147483647:
            final = 2147483647
        elif final < -2147483648:
            final = -2147483648
        

    
        return final