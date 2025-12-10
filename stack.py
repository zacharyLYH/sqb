stack = []

# Adding 3 items to the stack
stack.append(1)
stack.append(2)
stack.append(3)

print("Original stack after adding: ", stack)

# Peeking the "top" element of the stack
# "top" element is the last element we added to the stack
last_element = stack[len(stack)-1] # len(stack)-1 gets the last item we added to the stack (3)
print("Top element: ", last_element)

# Popping the "top" element of the stack
stack = stack[:len(stack)-1] # pop() removes the last item we added to the stack (3)
print("Popped first element: ", stack)

stack = stack[:len(stack)-1] # (2)
print("Popped second element: ", stack)