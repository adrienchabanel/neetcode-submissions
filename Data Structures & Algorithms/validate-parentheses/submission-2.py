class Solution:
    def isValid(self, s: str) -> bool:
        
        # s = [ (,[,{,},],) ]
        
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for char in s:

            # Si le caractère est ouvrant
            if char not in pairs:
                stack.append(char)

            # Si le caractère est fermant
            else:

                # Vérifier que la pile n'est pas vide
                if len(stack) == 0:
                    return False

                # Récupérer le dernier caractère ouvrant
                last_char = stack.pop()

                # Récupérer le caractère ouvrant attendu
                expected_char = pairs[char]

                # Comparer les deux caractères
                if last_char != expected_char:
                    return False

        # Vérifier que toutes les parenthèses sont fermées
        return len(stack) == 0