class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree):

            q = deque()
            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)
            result = []

            while q:
                node = q.popleft()
                result.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) != len(indegree):
                return []

            return result

        sortedGroups = topoSort(groupGraph, groupIndegree)

        if not sortedGroups:
            return []

        sortedItems = topoSort(itemGraph, itemIndegree)

        if not sortedItems:
            return []

        itemsInGroup = [[] for _ in range(m)]

        for item in sortedItems:
            itemsInGroup[group[item]].append(item)
        ans = []

        for g in sortedGroups:
            ans.extend(itemsInGroup[g])

        return ans