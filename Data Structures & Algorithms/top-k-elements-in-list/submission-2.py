class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        #first we need to find fre
        hashmap={}
        for num in nums:
            hashmap[num]=hashmap.get(num,0)+1
        # res=[]
        # for i in range(k):
        #     max_element=0
        #     max_count=0
        #     for key,value in hashmap.items(): #we are iteration through entire hashmap and finding the max freq elemnt appending and then delating and repeating the process until we get k eleemnt
        #         if value>max_count:
        #             max_count=value
        #             max_element=key
        #     res.append(max_element)
        #     del(hashmap[max_element])
        # return res
        import heapq
        heap=[]
        for key,value in hashmap.items():
            heapq.heappush(heap,(-value,key))
        res=[]
        for i in range(k):
           val,key= heapq.heappop(heap)
           res.append(key)
        return res

        



