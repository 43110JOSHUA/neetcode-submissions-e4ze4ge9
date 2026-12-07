class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # any triplet that has a value greater than the target at any index can never be used
        # because merging only increases values

        good = set()
        for triple in triplets:
            if triple[0] <= target[0] and triple[1] <= target[1] and triple[2] <= target[2]:
                if triple[0] == target[0]:
                    good.add(0)
                if triple[1] == target[1]:
                    good.add(1)
                if triple[2] == target[2]:
                    good.add(2)
        
        if len(good) == 3:
            return True
        return False