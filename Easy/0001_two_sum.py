"""
Problème : 1. Two Sum 
Lien : https://leetcode.com
Difficulté : Easy
Mécanisme : Dictionnaire (Table de hachage) pour mémoriser les index.
Logique : On parcourt la liste en une seule passe. Pour chaque nombre, on calcule 
son complément (target - n). S'il est déjà présent dans le dictionnaire, on renvoie 
les deux index ; sinon, on enregistre le nombre actuel avec son index.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, n in enumerate(nums):
            missing = target - n
            if missing in seen:
                return [seen[missing], i]
            seen[n] = i
        return []
        
      
