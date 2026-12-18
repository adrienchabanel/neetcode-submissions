class Solution:
    def isValid(self, s: str) -> bool:

        # Adrien - 18/12/2026

                # s = [ (,[,{,},],) ]

                stack = []
                pairs = {')':'(',']':'[','}':'{'}

                for parenthese in s:

                    # si la parenthese est ouvrante
                    if parenthese not in pairs:
                        stack.append(parenthese)

                    # si la parenthese est fermante et que la stack n'est pas vide
                    elif stack and pairs[parenthese] == stack[-1]:
                        stack.pop()

                    # si la parenthese est fermante et que la stack est vide
                    else:
                         return False
                
                return True if not stack else False