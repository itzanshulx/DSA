class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res=[]

        for i in range(numRows):
            value=1
            row=[]
            for j in range(i+1):
                row.append(value)
                value=value*(i-j)//(j+1)
            res.append(row)
        return res