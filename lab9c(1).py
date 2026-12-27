# Define a function for linear search
def linear_search(lst, element):
    # Iterate through each index of the list
    for i in range(len(lst)):
        # Check whether the current element matches
        if lst[i] == element:
            # Return the position of the first occurrence
            return i
    # Return message if element is not found
    return "not found"
# Create a list of numbers
numbers = [10, 20, 30, 40, 50]
# Search for the required element
result = linear_search(numbers, 30)
# Display the search result
print("Element found at index:", result)