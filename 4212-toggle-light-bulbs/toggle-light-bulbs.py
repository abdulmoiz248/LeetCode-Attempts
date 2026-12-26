class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        on = set()
        for i in bulbs:
            if i not in on:
                on.add(i)
            else:
                on.remove(i)
        return sorted(list(on))

        