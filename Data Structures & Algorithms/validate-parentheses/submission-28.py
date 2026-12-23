class Solution:
    def isValid(self, s: str) -> bool:
        #Adrien - 23/12/2026

        stack = []
        pairs = {')':'(', ']':'[', '}':'{'}

        for paranthese in s:

            # paranthese ouvrante
            if paranthese not in pairs:
                stack.append(paranthese)

            # paranthese fermante    
            else:
                if len(stack) == 0 or pairs[paranthese] != stack.pop():
                    return False
       
        if len(stack) == 0:
            return True
        else:
            return False
        

