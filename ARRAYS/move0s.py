#Given an array nums, write a function to move all 0's to the end of it while maintaining the relative order of the non-zero elements.
#Example:
#Input: [0,1,0,3,12]
#Output: [1,3,12,0,0]

def swap_move(array):
    z = 0
    for i in range(len(array)):
        if array[i] != 0:
            array[i], array[z] = array[z], array[i]
            z += 1
    return array
print(swap_move(array))
#In this solution, we traverse the array and swap every non-zero element with itself until we find a 0
#Then we swap the next non-zero element with the 0 and we keep doing this until we have looped over the entire array.
#This seems like a cleaner solution to the first one but still there are lots of unnecessary swaps going on here.
#Still, we are looping over the array once and the swapping is done in constant time, so overall time complexity is O(n)


#A one-liner :

def one_liner_move(array):
    array.sort(key=bool, reverse=True)
    return array

print(one_liner_move(array))

#What this does is it sorts the array in place using the key as boolean.
#Now the integer 0 is considered as boolean 0 and all other integers are considered as boolean 1
#So providing the key as bool, we are telling the sort method to sort the array on the basis of boolean values
#The 0's , which are considered as 0, come first, and the remaining numbers, considered as 1, come next, in their original order.
#The reverse=True reverses this arrangement so that the 0's are all the end and the non-zero numbers at the front.
#The complexity for this is O(nlog n) as the complexity of Python's built-in sort method is O(nlog n)
