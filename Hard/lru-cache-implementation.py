from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

        # Your code here
        pass
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]
        pass
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
        # Your code here
        pass

# Read and process operations
capacity = int(input())
cache = LRUCache(capacity)
n = int(input())
results = []
for _ in range(n):
    op = input().split()
    if op[0] == 'get':
        results.append(str(cache.get(int(op[1]))))
    else:
        cache.put(int(op[1]), int(op[2]))
print('\n'.join(results))