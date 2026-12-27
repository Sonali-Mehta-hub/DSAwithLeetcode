class Solution:
    def helper(self,candidates:list[int], n:int,ds:list[int],ans:list[list[int]],target:int,ind:int):
        if ind == n:
            if target == 0:
                ans.append(ds.copy())
                
            return
        
        if candidates[ind] <= target:
            ds.append(candidates[ind])
            self.helper(candidates, n , ds, ans, target-candidates[ind],ind)
            ds.pop()
        
        self.helper(candidates, n , ds, ans, target, ind+1)


    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        ans = []
        ds = []
        self.helper(candidates,n,ds, ans,target,0)
        return ans