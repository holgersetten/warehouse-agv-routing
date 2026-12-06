from collections import deque
import heapq

# HELPER METHODS

def reconstruct_path(parent, goal):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]

def manhattan(state, goal):
    return abs(state[0] - goal[0]) + abs(state[1] - goal[1])

# ALGORITHMS

def bfs(warehouse, track_expanded=False):
    start = warehouse.start
    goal = warehouse.goal

    frontier = deque([start])
    visited = {start}
    parent = {start: None}

    expanded_nodes = 0
    expanded_states = set() if track_expanded else None
    peak_frontier_size = 1

    while frontier:
        current = frontier.popleft()

        if current == goal:
            path = reconstruct_path(parent, goal)

            return {
                "status" : "SUCCESS",
                "path" : path,
                "path_length" : len(path) - 1,
                "expanded_nodes" : expanded_nodes,
                "peak_frontier_size" : peak_frontier_size,
                "expanded_states": expanded_states
             }
        expanded_nodes += 1

        if track_expanded:
            expanded_states.add(current)

        for neighbour in warehouse.get_neighbours(current):
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = current
                frontier.append(neighbour)

        peak_frontier_size = max(
            peak_frontier_size, len(frontier)
        )

    return {
        "status" : "NO_PATH",
        "path" : None,
        "path_length" : None,
        "expanded_nodes" : expanded_nodes,
        "peak_frontier_size" : peak_frontier_size,
        "expanded_states": expanded_states
    }

def gbfs(warehouse, track_expanded=False):
    start = warehouse.start
    goal = warehouse.goal

    frontier = [(manhattan(start, goal), start)]
    visited = {start}
    parent = {start: None}

    expanded_nodes = 0
    expanded_states = set() if track_expanded else None
    peak_frontier_size = 1

    while frontier:
        _, current = heapq.heappop(frontier)

        if current == goal:
            path = reconstruct_path(parent, goal)

            return {
                "status" : "SUCCESS",
                "path" : path,
                "path_length" : len(path) - 1,
                "expanded_nodes" : expanded_nodes,
                "peak_frontier_size" : peak_frontier_size,
                "expanded_states": expanded_states
            }

        expanded_nodes += 1

        if track_expanded:
            expanded_states.add(current)

        for neighbour in warehouse.get_neighbours(current):
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = current

                priority = manhattan(neighbour, goal)

                heapq.heappush(frontier, (priority, neighbour))

            peak_frontier_size = max(
                peak_frontier_size, len(frontier)
            )

    return {
    "status": "NO_PATH",
    "path": None,
    "path_length": None,
    "expanded_nodes": expanded_nodes,
    "peak_frontier_size": peak_frontier_size,
    "expanded_states": expanded_states
}

def astar(warehouse, track_expanded=False):
    start = warehouse.start
    goal = warehouse.goal

    frontier = [(manhattan(start, goal), start, 0)]
    parent = {start: None} 
    g_score = {start: 0}                            # best known cost from start to every node

    expanded_nodes = 0
    expanded_states = set() if track_expanded else None
    peak_frontier_size = 1

    while frontier:
        _, current, current_g = heapq.heappop(frontier) 

        if current_g != g_score[current]:           # current_g = cost when the node was added to frontier
            continue

        if current == goal:
            path = reconstruct_path(parent, goal)

            return {
                "status" : "SUCCESS",
                "path" : path,
                "path_length" : len(path) - 1,
                "expanded_nodes" : expanded_nodes,
                "peak_frontier_size" : peak_frontier_size,
                "expanded_states": expanded_states
            }

        expanded_nodes += 1

        if track_expanded:
            expanded_states.add(current)

        for neighbour in warehouse.get_neighbours(current):
            tentative_g = current_g + 1                          # tentative_g = cost if we go via current node

            if tentative_g < g_score.get(neighbour, float("inf")):
                g_score[neighbour] = tentative_g
                parent[neighbour] = current

                priority = tentative_g + manhattan(neighbour, goal) # priority = sum of actual and estimated cost

                heapq.heappush(
                    frontier,
                    (priority, neighbour, tentative_g)
                )

        peak_frontier_size = max(
                peak_frontier_size, len(frontier)
        )

    return {
        "status": "NO_PATH",
        "path": None,
        "path_length": None,
        "expanded_nodes": expanded_nodes,
        "peak_frontier_size": peak_frontier_size,
        "expanded_states": expanded_states
    }