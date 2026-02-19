class MyHashMap:
    def __init__(self):
        # Your code here
        pass
    
    def put(self, key: int, value: int) -> None:
        # Your code here
        pass
    
    def get(self, key: int) -> int:
        # Your code here
        pass
    
    def remove(self, key: int) -> None:
        # Your code here
        pass

# Read and process operations
hashmap = MyHashMap()
n = int(input())
results = []
for _ in range(n):
    op = input().split()
    if op[0] == 'put':
        hashmap.put(int(op[1]), int(op[2]))
    elif op[0] == 'get':
        results.append(str(hashmap.get(int(op[1]))))
    else:
        hashmap.remove(int(op[1]))
print('\n'.join(results))