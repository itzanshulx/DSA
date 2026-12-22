class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def merge_sort(nums):
            # count=0
            if len(nums)<=1:return nums,0
            
            mid=len(nums)//2
            left,count1=merge_sort(nums[:mid])
            right,count2=merge_sort(nums[mid:])
            count=count1+count2
            j=0
            for i in range(len(left)):
                while j<len(right) and left[i]>2*right[j]:
                    j+=1
                count+=j
            i=j=0
            temp=[]
            while i<len(left) and j<len(right):
                if left[i]<=right[j]:
                    temp.append(left[i])
                    i+=1
                else:
                    temp.append(right[j])
                    j+=1
            temp.extend(left[i:])
            temp.extend(right[j:])
            return temp,count
        return merge_sort(nums)[1]
