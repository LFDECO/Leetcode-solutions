class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        if len(arr)==1:
            return 1
        max_len=1
        prev_dir=0
        curr_len=1
        for i in range(1,len(arr)):
            if arr[i-1]<arr[i]:
                    curr_dir=1
                    if curr_dir!=prev_dir:
                        curr_len+=1
                    if curr_dir==prev_dir:
                        curr_len=2
                    prev_dir=curr_dir
                    max_len=max(max_len,curr_len)
            if arr[i-1]>arr[i]:
                    curr_dir=-1
                    if curr_dir!=prev_dir:
                        curr_len+=1
                    if curr_dir==prev_dir:
                        curr_len=2
                    prev_dir=curr_dir
                    max_len=max(max_len,curr_len)
            if arr[i-1]==arr[i]:
                    curr_dir=0
                    prev_dir=curr_dir
                    curr_len=1
                    max_len=max(max_len,curr_len)
        return max_len


