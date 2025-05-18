#Given an integer array nums, find the contiguous subarray (containing at least one number) which has the largest sum and return its sum.
#Use the Kadane's algorithm.
#In this, we loop over the array and for every iteration we check for the maximum subarray ending at that index.
#Now the maximum subarray ending at a particular index can be either of two things:
#1. Sum of the maximum subarray ending at the previous index + the element at the current index, or
#2. The current element only.
def kadane(array):
    maximum = maxarray = array[0]
    for i in range(1,len(array)):
        maxarray = max(array[i], maxarray+array[i])
        maximum = max(maxarray, maximum)
    return maximum

print(kadane(array))

#We set the variables maximum and maxarray to the value of the first element of the array.
#Then we loop over the entire array from the first index.
#At every iteration, we update the value of maxarray to be the maximum among the current element
#and the sum of the maxarray ending at the previous index and the current element
#This way, maxarray stores the maximum subarray ending at index i
#And the variable maximum stores the maximum among all the maxarrays ending at every index, effectively storing the global maximum
#Since this requires only one for loop, the time complexity is an efficiently O(n)!
