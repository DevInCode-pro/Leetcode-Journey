class Solution:
    def recoverOrder(self, order: list[int], friends: list[int]) -> list[int]:
        friends_set = set(friends)
        answer = []

        for i in order:
            if i in friends_set:
                answer.append(i)

        return answer
