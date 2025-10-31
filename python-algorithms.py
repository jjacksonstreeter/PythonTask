# TASK 1 - Create a variable that is the sum of two 
x = 6
y = 4
sum = x + y
print(sum)
 
# TASK 2 - Create an array and then create a new variable that is equal to the last element in the array
Numbers = [5,10,15,20,25]
last_element = Numbers[-3]
print(last_element)
 
# TASK 3 - Create a conditional statement that will log "success" to the console with a truthy statement, and it will also log "error" with a falsely statement

is_available = True

if is_available:
    print("success")
else:
    print("error")
 
 
# TASK 4 - Create a loop that will log to the console exactly 4 times
#loop that runs 4 times

for i in range(4):
   print("Loop Number:", i + 1)

"""
TASK 5 - Create a function called max that returns the biggest number in a given array
 
Examples:
 
max([1,27,1,5])
 
Output: 27
 
max([-9000, 237891, 2779, 0, 32.7, 9])
 
Output: 237891
"""
def max(numbers: list):
    biggest = numbers[0]          
    for n in numbers:            
        if n > biggest:          
            biggest = n          
    return biggest  
print(max([30,12,19,120])) 
"""


TASK 6 - Create a function called sum that returns the sum of numbers from a given array
 
Examples:
 
sum([1,2,3,4]);
 
Output: 10
 
sum([32.7, -45.5, 0, 31])
 
Output: 18.2
"""
def sum(numbers):
    total = 0                
    for num in numbers:      
        total += num          
    return total              
 
print(sum([7, 5, 13, 8]))     
"""
TASK 7 - Create a function called reverseString that reverses a string and returns the reversed string
 
Examples:
 
reverseString("Hello world")
 
Output: "dlrow olleH"
 
reverseString("My name is Collin")
 
Output: "nilloC si eman yM"
"""
 
"""
TASK 8 - Create a function called reverseArray that reverses the order of elements in an array and returns it
 
Examples:
 
reverseArray([1,2,3,4,5])
 
Output: [5,4,3,2,1]
 
reverseArray(["Hello", "my", 5, true])
 
Output: [true, 5, "my", "Hello"]
"""
 
 
"""
TASK 9 - Create a function called sortNumbers that orders an array of
integers, floating point, or negative numbers from smallest to greatest and returns the array
 
Examples:
 
sortNumbers([5,7,2,8])
 
Output: [2,5,7,8]
 
sortNumbers([-3, 4.5, 2.1, -67, 987])
 
Output: [-67, -3, 2.1, 4.5, 987]
"""
 
"""
TASK 10 - Create a function called firstOccurrence that searches for a specific number and it's
first occurrence in an array, if the number is found, return
the index that the number is at. if it is not found, return "Number not found". The function
should have two parameters: an array and a number to search for
 
Examples:
 
firstOccurrence([1,3,7,2, -4], 7)
 
Output: "First occurrence of 7 was found at index 2"
 
firstOccurrence([-3, 3, 3, 6, 1], 3)
 
Output: "First occurrence of 3 was found at index 1"
 
firstOccurrence([3.7, -2, 6, 90, 1], 798)
 
Output: "798 was not found"
"""