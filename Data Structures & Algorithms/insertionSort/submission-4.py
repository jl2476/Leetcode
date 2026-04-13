# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        state = [pairs[:]] if pairs else []

        size = len(pairs)

        # i represents the number of passes in the algo
        for i in range(1, size):
            # curr pos - 1 is the potential left most position we can move it to
            key = pairs[i] # store the value that is not changing aka static
            curr_pos = i
            # subtracts at the start of the loop
            while (curr_pos) > 0 and key.key < pairs[curr_pos - 1].key :
                pairs[curr_pos] = pairs[curr_pos - 1]
                curr_pos -= 1
            pairs[curr_pos] = key
            state.append(pairs[:])
        return state 
        