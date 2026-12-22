class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity: int):
        self.items = {}
        self.cap = capacity
        self.lru = None
        self.mru = None

    def remove(self, node):
        if node.prev:
            node.prev.next = node.next
        else:
            self.lru = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            self.mru = node.prev

        node.prev = None
        node.next = None

    def insert(self, node):
        # Insert as MRU
        if self.mru:
            self.mru.next = node
            node.prev = self.mru
        else:
            self.lru = node

        self.mru = node

    def get(self, key: int) -> int:
        if key not in self.items:
            return -1

        node = self.items[key]
        self.remove(node)
        self.insert(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.items:
            node = self.items[key]
            node.val = value
            self.remove(node)
            self.insert(node)
        else:
            node = Node(key, value)
            self.items[key] = node
            self.insert(node)

        if len(self.items) > self.cap:
            node = self.lru
            self.remove(node)
            del self.items[node.key]