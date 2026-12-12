# DSA Program 20: Priority queue (smaller number = more important)
class PriorityQueue:
    def __init__(self):
        self.items = []

    def insert(self, data, priority):
        self.items.append((priority, data))

    def remove(self):
        if len(self.items) == 0:
            print("Queue is empty")
            return None
        best = self.items[0]
        for item in self.items:
            if item[0] < best[0]:
                best = item
        self.items.remove(best)
        return best[1]

pq = PriorityQueue()
pq.insert("Fever", 2)
pq.insert("Cold", 5)
pq.insert("Accident", 1)
print(pq.remove())   # Accident (priority 1 is the most urgent)
print(pq.remove())   # Fever
