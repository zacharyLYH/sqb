# Stacks and Queues
### What's the difference between standing in line in McDonalds and picking your outfit of the day?
- In McDonalds, you line up from the back and wait your turn, no matter how long the line is. (hopefully)
- In picking your outfit, if you have nobody to impress, you'll just take the first thing you see. Something at the top of your T Shirt pile, maybe.

> In a queue, you are **First In First Out (FIFO)**. In your clothes pile, you are **Last In First Out (LIFO)**.

- From here on out, we call the "McDonalds line" a **Queue**, and the "clothes pile" a **Stack**.

### Why are we talking about this?
Different events are modelled differently! All we're doing is representing real world events with programming!

Let's visualize: https://dsvisualizer.sudeepmishra.com.np/


# Bubble Sort
### Sort? 
Yes. If you have a list of numbers, and you want them in order, you sort them. If you have a list of names, and you want them in order, you sort them. If you have a list of anything, and you want them in order, you sort them.

### Why sort?
- Find things easier (library)
- Helps us see patterns (who's struggling in class)

### Bubble Sort? 
1. Compare 2 adjacent numbers
```
Compare 10 and 9
[10,9,8]
```
2. If the first number is greater than the second, swap them. Move to the next pair.
```
Since 10 > 9, swap them
[9,10,8]
```
3. Repeat step 1 and 2 until the list is sorted.
```
Since 10 > 8, swap them
[9,8,10]
We've reached the end. Go back to the front. Since 9 > 8, swap them.
[8,9,10]
Done
```

Let's visualize: https://upload.wikimedia.org/wikipedia/commons/c/c8/Bubble-sort-example-300px.gif


> By moving the bigger number to the back, we keep trying to "throw" the biggest number to the back. 
