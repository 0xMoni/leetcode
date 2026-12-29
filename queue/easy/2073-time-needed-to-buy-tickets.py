"""
2073. Time Needed to Buy Tickets
https://leetcode.com/problems/time-needed-to-buy-tickets/
Difficulty: Easy
Topic: Queue

Approach: No need to simulate the queue; add up how many tickets each person buys before person k finishes. Anyone at or before k buys at most tickets[k]. Anyone after k buys at most tickets[k] - 1, because the line stops once k buys their last ticket.
Time: O(n)   Space: O(1)
"""

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        time = 0


        for i in range(len(tickets)):
            if i <= k:
                time += min(tickets[i], tickets[k])
            else:
                time += min(tickets[i], tickets[k] - 1)


        return time
