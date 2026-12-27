# Define a function to check common members
def common_members(list1, list2):
    # Iterate through the first list
    for item in list1:
        # Check whether the item exists in the second list
        if item in list2:
            # Return True if a common member is found
            return True
    # Return False if no common member is found
    return False
# Create the first data set
list1 = [10, 20, 30, 40]
list2 = [50, 60, 30, 80]
# Create the second data set
list3 = [1, 2, 3, 4]
list4 = [5, 6, 7, 8]
# Call the function with the first data set
print("First data set:", common_members(list1, list2))
# Call the function with the second data set
print("Second data set:", common_members(list3, list4))