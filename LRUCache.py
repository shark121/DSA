# class cacheItem:
#
#     def __init__(self, key, value):
#         self.used = 0
#         self.key = key
#         self.value = value


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.recent = []
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.cache:
            self.recent.remove(key)
            self.recent.append(key)
            # print(self.recent)
            return self.cache[key]
        else:
            # print(self.recent)
            return -1

    def put(self, key: int, value: int) -> None:
        curr_cap = len(self.cache)

        if key in self.cache:
            self.cache[key] = value
            self.recent.remove(key)
            self.recent.append(key)

        else:
            if self.capacity > curr_cap:
                self.cache[key] = value
                self.recent.append(key)

            else:
                lru = self.recent.pop(0)
                del self.cache[lru]
                self.cache[key] = value
                self.recent.append(key)
                self.recent.remove(key)
                self.recent.append(key)

        # print(self.recent)
        return None


c = LRUCache(3)

c.put("i", 3)
c.put("j", 3)
c.put("k", 3)
c.get("i")
c.get("i")
c.get("i")
c.get("j")
c.put("l", 3)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
