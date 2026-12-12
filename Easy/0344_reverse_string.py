"""
Problème : 344. Reverse String
Difficulté : Easy
Lien : https://leetcode.com/problems/reverse-string/
Mécanisme : Deux pointeurs opposés ( l, r) avançant simultanément vers le centre pour inverser la liste sur place
en mémoire O(1)
Logique : 1. On utilise la technique de deux pointeurs placés dans les extrémités de la liste de caractères (l, r).
          2. Tant que la condition de la boucle est vraie c'est à dire ( l < r) , on échange s[l] et s[r] 
          puis on rapproche les deux pointeurs vers le centre en même temps.
    
"""

class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l, r = 0, len(s) -1
        while l < r:
            s[l], s[r] = s[r], s[l]
            l+=1
            r-=1
        
