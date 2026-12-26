""" queue opeerations:
Enqueue : Insert element.
Dequeue : Remove front element."""
from collections import deque
q = deque()
# Enqueue
q.append(10)
q.append(20)
q.append(30)
print(q)
# Dequeue
q.popleft()# removes the left side of the  starting value.
print(q)
q.appendleft(5)# adds the value at left side starting.
print(q)