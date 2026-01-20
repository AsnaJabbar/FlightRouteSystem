from .models import Airport, Route
from collections import deque
import heapq

def find_nth_node(start_code, n, position):
    """
    Finds the Nth node in a specific direction (left/right) from the start node.
    """
    current_code = start_code
    path = [current_code]
    
    for _ in range(n):
        try:
            # Find the outgoing route with the specified position
            route = Route.objects.get(source__code=current_code, position=position)
            current_code = route.destination.code
            path.append(current_code)
        except Route.DoesNotExist:
            return None, path # path broken
        except Route.MultipleObjectsReturned:
            # Should not happen if data is clean, but handle gracefully
            # Assuming strictly one left/right per node as per binary tree implication
             return None, path

    return current_code, path

def find_longest_duration_node(start_code):
    """
    Finds the node with the longest accumulated duration from the start node.
    Returns (node_code, max_duration, path).
    Using BFS to traverse.
    """
    # Queue stores (current_node_code, current_duration, path_list)
    queue = deque([(start_code, 0, [start_code])])
    
    max_duration = -1
    furthest_node = None
    best_path = []
    
    # To prevent cycles if any, though "left/right" implies tree/DAG usually. 
    # But let's handle general cyclic graphs just in case.
    # However, if we want longest path in DAG, BFS/DFS works. 
    # If cyclic, longest path is NP-hard. We assume DAG (Tree) structure effectively.
    
    while queue:
        curr, cost, path = queue.popleft()
        
        if cost > max_duration:
            max_duration = cost
            furthest_node = curr
            best_path = path
            
        routes = Route.objects.filter(source__code=curr)
        
        if not routes:
             continue

        for route in routes:
            # Check for cycles to avoid infinite loops
            if route.destination.code not in path:
                queue.append((route.destination.code, cost + route.duration, path + [route.destination.code]))
                
    return furthest_node, max_duration, best_path

def find_shortest_path(start_code, end_code):
    """
    Finds the shortest path between two airports based on duration.
    Uses Dijkstra's algorithm.
    """
    # Priority Queue: (current_duration, current_node_code, path)
    pq = [(0, start_code, [start_code])]
    visited = set()
    
    while pq:
        cost, curr, path = heapq.heappop(pq)
        
        if curr in visited:
            continue
        visited.add(curr)
        
        if curr == end_code:
            return cost, path
        
        routes = Route.objects.filter(source__code=curr)
        for route in routes:
            if route.destination.code not in visited:
                 heapq.heappush(pq, (cost + route.duration, route.destination.code, path + [route.destination.code]))
                 
    return None, [] # No path found
