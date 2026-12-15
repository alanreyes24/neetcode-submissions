class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        product = 1
        zero_counter = 0
        result = []

        for num in nums:

            if num == 0:
                zero_counter += 1
            else:
                product *= num
        
        for num in nums:

            if zero_counter == 0:
                result.append(product//num)
            elif zero_counter == 1:
                if num == 0:
                    result.append(product)
                else:
                    result.append(0)
            else:
                result.append(0)


        return result