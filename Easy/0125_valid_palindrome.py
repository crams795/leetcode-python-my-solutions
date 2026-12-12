""
Problème : 125. Valid Palindrome
Lien : https://leetcode.com/problems/valid-palindrome/
Difficulté : Easy
Mécanisme : Deux pointeurs opposés ( l , r ) avec mouvement indépendant pour ignorer les caractères
  non alphanumériques( .isalnum()), temps O(n) et mémoire O(1)
Logique : 1. Deux pointeurs partent des extrémités vers le centre et ignorent individuellement les caractères non alphanumériques (.isalnum()). 
          2. Dès que les deux pointeurs sont sur un caractère valide, on les compare en minuscules (.lower()) avant de les avancer ensemble. »
""





class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0 , len(s)- 1
        while l < r:
            if not s[l].isalnum():
                l+=1
            elif not s[r].isalnum():
                r-=1
            else:
                 if s[l].lower()==s[r].lower():
                    l+=1
                    r-=1
                 else:
                    return False
        return True
