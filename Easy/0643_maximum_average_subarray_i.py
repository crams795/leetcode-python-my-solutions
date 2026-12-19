"""
Problème : 643. Maximum Average Subarray I
Difficulté : Easy
Lien : https://leetcode.com
Mécanisme : Fenêtre glissante (Sliding Window) à taille fixe k en temps O(n) et mémoire O(1).
Logique : 1. On calcule d'abord la somme des k premiers éléments pour initialiser somme_fenetre et max_somme.
          2. On fait glisser la fenêtre d'un cran vers la droite en ajoutant le nouvel élément (nums[r]) et en retirant l'ancien (nums[l]), puis on divise max_somme par k à la fin.
"""


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        somme_fenetre = sum(nums[:k])
        max_somme = somme_fenetre
        l, r = 0, k
        while r <= len(nums)-1:
            somme_fenetre+= nums[r] - nums[l]
            if somme_fenetre > max_somme:
                max_somme = somme_fenetre
            l+=1
            r+=1
        return max_somme / k 
