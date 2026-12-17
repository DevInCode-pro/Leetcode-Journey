class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        start,target=tuple(nums),tuple(sorted(nums))
        pq=[(0,start)]
        dist={start:0}
        ops=list(zip(pre,cost))
        while pq:
            d,cur=heapq.heappop(pq)
            if cur==target:
                return d
            if d> dist[cur]:
                continue
            for p,c in ops:
                nxt=cur[:p][::-1]+cur[p:]
                if d+c <dist.get(nxt,float('inf')):
                    dist[nxt]=d+c
                    heapq.heappush(pq,(d+c,nxt))
        return -1
















