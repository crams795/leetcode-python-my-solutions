"""
Problème : 704. Binary Search
Difficulté : Easy
Lien : https://leetcode.com
Mécanisme : Recherche binaire (Binary Search) avec deux bornes (left, right) en temps O(log n) et mémoire O(1).
Logique : 1. On place deux pointeurs aux extrémités du tableau trié (left = 0, right = len(nums) - 1).
          2. Tant que left <= right, on calcule l'index central (mid) et on élimine la moitié inutile en déplaçant left ou right jusqu'à trouver target.
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left , right = 0, len(nums)-1
        while left <= right :
            mid = (left + right) // 2
            if nums[mid] < target :
                left = mid + 1
            elif nums [mid] > target:
                right = mid - 1
            else:
                return mid
        return -1
