class Solution:
    def isValid(self, s: str) -> bool:

        # Adrien - 18/12/2026

        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for parenthese in s:

            # Parenthèse ouvrante : empiler
            if parenthese not in pairs:
                stack.append(parenthese)

            # Parenthèse fermante avec une correspondance : dépiler
            elif stack and pairs[parenthese] == stack[-1]:
                stack.pop()

            # Stack vide ou mauvaise correspondance
            else:
                return False

        # Vérifier que toutes les parenthèses ont été fermées
        return not stack