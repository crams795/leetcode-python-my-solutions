""" 
Problème : 283. Move Zeroes
Difficulté : Easy
Lien : https://leetcode.com/problems/move-zeroes/
Mécanisme: Deux pointeurs dans le même sens ( slow, fast) pour échanger les éléments non nuls sur place
et repousser les zéros à la fin en mémoire O(1)
Logique : 1. On cherche les éléments non nuls avec (fast) pour les ramener vers la gauche (à la position slow), ce qui repousse automatiquement les zéros vers la droite.
          2. On avance d'un cran le pointeur slow après échange entre les éléments différents de zéro et les zéros.

"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(len(nums)):
           if nums[fast]!= 0:
               nums[slow] , nums[fast] = nums[fast], nums[slow]
               slow+= 1
       
