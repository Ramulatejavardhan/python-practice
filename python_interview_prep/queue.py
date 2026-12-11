""" queue opeerations:
Enqueue : Insert element.
Dequeue : Remove front element.
Front : First element.
Rear : Last element."""
from collections import deque
q = deque()
# Enqueue
q.append(10)
q.append(20)
q.append(30)
print(q)
# Dequeue
q.popleft()
print(q)
q.appendleft(5)
print(q)