class Queue:
    def __init__(self):
        self.q = []

    def enq(self, val):
        self.q.append(val)

    def deq(self):
        return self.q.pop(0)

    def all(self):
        return self.q




def bfs(graph, source, q=Queue(), t=set()):
    print(source)
    t.add(source)

    for el in graph[source]:
        if el not in t and el not in q.all():
            q.enq(el)
            bfs(graph, q.deq(), q, t)


g = {
    "a" : ["c", "b"],
    "b" : ["d"],
    "c" : ["e"],
    "d" : ["f"],
    "e" : [],
    "f" : []
}

bfs(g, "a")
