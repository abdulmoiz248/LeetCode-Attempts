class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        arr = set()
        for i in s:
            try:
                arr.add(int(i))
            except:
                pass

        print(arr)
        
        if len(arr) < 2:
            return -1
        return sorted(list(arr), reverse=True)[1]



        