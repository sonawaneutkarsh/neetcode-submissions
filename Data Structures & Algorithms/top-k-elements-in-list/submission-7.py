class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={} #num->frequency

        for i in nums:
            dict1[i]=dict1.get(i,0)+1

        frequencies=sorted(dict1.items(), key=lambda item: item[1], reverse=True) # i searched how to sort by values not key.
        output=[]
        for i in list(frequencies[:k]):
            output.append(i[0])
            
        return output

