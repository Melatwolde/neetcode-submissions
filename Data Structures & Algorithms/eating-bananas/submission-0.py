class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        ans = right

        while left <= right:
            mid = (left + right) // 2
            hours = sum((p + mid - 1) // mid for p in piles)
            if hours <= h:
                ans = mid       
                right = mid - 1
            else:
                left = mid + 1 
                
        return ans









# piles =[]
# h= to finish 
# k = ? 
# piles = [1,4,3,2] max =4
# k =1 1/1, 4/1 , 3/1 ,3/3, 2/4
# total  = 1+4+3+1+0.5 > 9
#  k= 2 1/2 , 2/2, 3/2, 4/2 
#  total = 0.5 + 1 + 1+2  4.5 <9
#  total = sum(p/k for p in piles )   
# total < = h:

# return k 



























