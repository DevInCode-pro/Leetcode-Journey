from typing import List


class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        friends_set = set(friends)
        answer = []

        for i in order:
            if i in friends_set:
                answer.append(i)

        return answer
