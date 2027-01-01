class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #we have a loop going thru strs, we establish dict1 as empty, if its not in dict1, we add it. sort that value first then enter it as a key and that same value as the first value. then we continue, if we encounter case where word.sort is found as a key in the dict1, then we append it as a list element to the current element in that dict value which is also a list. then after we are done iterating thru the list, we output all values in the dict1.

        anagrams={}
        for i in strs:
            if "".join(sorted(i)) not in anagrams:
                anagrams["".join(sorted(i))]=[i]
            else:
                anagrams["".join(sorted(i))]+=[i]
        return list(anagrams.values())
            