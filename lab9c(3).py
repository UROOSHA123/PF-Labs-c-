# Define a function to merge two sorted lists
def merge_lists(list1, list2):
    # Combine both lists into one list
    merged = list1 + list2
    # Sort the merged list in ascending order
    merged.sort()
    # Return the final sorted list
    return merged
# Create the first sorted list
list1 = [2, 5, 8, 10]
# Create the second sorted list
list2 = [1, 4, 6, 9]
# Call the function to merge both lists
result = merge_lists(list1, list2)
# Display the merged sorted list
print("Merged sorted list:", result)