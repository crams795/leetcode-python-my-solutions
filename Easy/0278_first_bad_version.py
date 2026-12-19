"""
Problème : 278. First Bad Version
Difficulté : Easy
Lien : https://leetcode.com
Mécanisme : Recherche binaire de première occurrence sur un intervalle (1 à n) en temps O(log n) et mémoire O(1).
Logique : 1. On cherche la première version défectueuse avec la condition stricte while l < r.
          2. Si mid est mauvaise, on réduit la borne droite à r = mid (sans l'exclure) ; sinon on avance l = mid + 1 jusqu'à converger vers la première mauvaise version.
"""


# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n 
        while l < r :
             mid = ( l + r ) // 2
             if isBadVersion(mid):
                r = mid
             else:
                l = mid + 1
        return l
        
