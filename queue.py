queue = []

# Adding 3 items to the queue
queue.append(1)
queue.append(2)
queue.append(3)

print("Original queue after adding: ", queue)

# Peeking the "front" element of the queue
# "front" element is the first element we added to the queue
first_element = queue[0] # queue[0] gets the first item we added to the queue (1)
print("Front element: ", first_element)

# Popping the "front" element of the queue
queue = queue[1:] # pop() removes the first item we added to the queue (1)
print("Popped first element: ", queue)

queue = queue[1:] # (2)
print("Popped second element: ", queue)