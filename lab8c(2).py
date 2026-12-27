# Create a list of four guests
guests = ["Ali", "Maaz", "Shanza", "Hamza"]
# Print invitation messages to all guests
for guest in guests:
    print("Dear", guest, "you are invited to dinner.")
# Display the name of the guest who cannot attend
print("\nAli cannot attend the dinner.")
# Delete Ali from the list using del statement
del guests[0]
# Insert a new guest at the same index
guests.insert(0, "Sara")
# Display updated invitation messages
print("\nUpdated Invitations:")
# Print invitations to all updated guests
for guest in guests:
    print("Dear", guest, "you are invited to dinner.")