
# Creating a set
A = {10, 20, 30, 40, 50}
print("Original Set:", A)

# Membership testing
print("Is 20 present?", 20 in A)
print("Is 60 present?", 60 in A)

# Add method
A.add(60)
print("After adding 60:", A)

# Remove method
A.remove(30)
print("After removing 30:", A)

# Discard method
A.discard(40)
print("After discarding 40:", A)