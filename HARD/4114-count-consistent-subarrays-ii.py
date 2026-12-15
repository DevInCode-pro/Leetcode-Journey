class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        total=0
        previous=[]
        min_stack=[]
        for i,num in enumerate(nums):
            left_bound=i
            while min_stack and min_stack[-1][0]>=num:
                _,left_bound=min_stack.pop()
            min_stack.append((num,left_bound))
            curr_states=[[num,i]]
            for prev_and, start_idx in previous:
                new_and=prev_and&num
                
                if curr_states[-1][0]==new_and:
                    curr_states[-1][1]=start_idx
                    
                else:
                    curr_states.append([new_and,start_idx])

            high_bound=len(min_stack)-1
            right_idx=i
            for and_val,left_idx in curr_states:
                low,high=0,high_bound
                pos= -1
                while low<=high:
                    mid=(low+high)//2
                    if min_stack[mid][0]==and_val:
                        pos=mid
                        break
                    elif min_stack[mid][0]< and_val:
                        low=mid+1
                    else:
                        high=mid-1

                if pos!= -1:
                    min_l=min_stack[pos][1]
                    min_r=min_stack[pos+1][1]-1 if pos+1 < len(min_stack) else i
                    overlap_l=max(left_idx,min_l)
                    overlap_r=min(right_idx,min_r)
                    if overlap_l <= overlap_r:
                        total+=overlap_r - overlap_l +1
                    high_bound=pos-1

                else:
                    high_bound=high
                right_idx=left_idx - 1
            previous=curr_states
        return total