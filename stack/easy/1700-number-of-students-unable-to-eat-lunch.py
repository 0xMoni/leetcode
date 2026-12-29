"""
1700. Number of Students Unable to Eat Lunch
https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/
Difficulty: Easy
Topic: Stack

Approach: Students can keep rotating, so their order doesn't matter, only how many want each type. Go through the sandwiches from the top, using up one matching student each time, and stop when nobody left wants the top sandwich. Whoever remains can't eat.
Time: O(n + m)   Space: O(1)
"""

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        count = [students.count(0), students.count(1)]


        for ele in sandwiches:
            if count[ele] == 0:
                break


            count[ele] -= 1


        return sum(count)
