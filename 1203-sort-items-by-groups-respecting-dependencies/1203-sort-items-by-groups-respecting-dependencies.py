from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 1. Assign unique group IDs to ungrouped (-1) items
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        # 2. Build graphs and in-degree arrays for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                # Add inter-group dependency if items are in different groups
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
        
        # Helper: Kahn's Topological Sort
        def topo_sort(graph: dict, indegree: List[int], total_nodes: int) -> List[int]:
            queue = deque([i for i in range(total_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == total_nodes else []
        
        # 3. Sort groups and items independently
        group_order = topo_sort(group_graph, group_indegree, group_id)
        if not group_order:
            return []
            
        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []
        
        # 4. Group sorted items together, then concatenate by sorted group order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)
            
        result = []
        for g in group_order:
            result.extend(grouped_items[g])
            
        return result