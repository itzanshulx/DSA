class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m,n=len(matrix),len(matrix[0])
        ans=[]
        left,top=0,0
        right,bot=n-1,m-1
        while left<=right and top<=bot:
            for i in range(left,right+1):
                ans.append(matrix[top][i])
            top+=1
            for i in range(top,bot+1):
                ans.append(matrix[i][right])
            right-=1
            if top<=bot:
                for i in range(right,left-1,-1):
                    ans.append(matrix[bot][i])
                bot-=1
            if left<=right:
                for i in range(bot,top-1,-1):
                    ans.append(matrix[i][left])
                left+=1

        return ans