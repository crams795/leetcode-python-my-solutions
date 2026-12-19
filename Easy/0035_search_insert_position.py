"""
Problème : 35. Search Insert Position
Difficulté : Easy
Lien : https://leetcode.com
Mécanisme : Recherche binaire (Binary Search) exploitant la borne gauche finale en temps O(log n) et mémoire O(1).
Logique : 1. On applique la recherche binaire classique sur le tableau trié tant que l <= r.
          2. Si la cible n'est pas trouvée, la boucle s'arrête lorsque l pointe exactement sur l'index où target doit être insérée, on renvoie donc l.
"""



class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums)-1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] < target :
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                return mid
        return l
    
