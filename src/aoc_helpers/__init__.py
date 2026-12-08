from collections import defaultdict

__all__ = [
    "Graph",
    "Grid",
    "get_input",
    "get_nested_lists",
    "get_two_lists",
    "get_two_sections",
    "measure_runtime",
]

def measure_runtime(fn):
    from time import time
    def wrapper(*args, **kwargs):
        start = time()
        result = fn(*args, **kwargs)
        end = time()
        print(f"{fn.__name__} executed in {end-start:.4g} seconds.")
        return result
    return wrapper

def get_input(filename: str):
    with open(filename) as file:
        return [line.rstrip() for line in file]
    
def get_two_sections(filename: str, line_cast=str):
    """
    Read `filename` and split it into two lists at the first empty line.
    `line_cast` is applied to each non-empty line (default returns the raw string).

    Returns: (first_list, second_list)

    Raises RuntimeError if no blank separator is found.
    """
    lines = get_input(filename)
    try:
        sep_idx = lines.index('')
    except ValueError:
        raise RuntimeError(f"No blank line separator found in {filename}")
    first = [line_cast(l) for l in lines[:sep_idx]]
    second = [line_cast(l) for l in lines[sep_idx + 1:]]
    return first, second

def get_two_lists(lines: list):
    first_list = []
    second_list = []
    for l in lines:
        splits = l.split()
        first_list.append(int(splits[0]))
        second_list.append(int(splits[1]))

    return first_list, second_list

def get_nested_lists(lines: list, typecast = int):
    outer_list = []
    for l in lines:
        splits = l.split()
        outer_list.append([typecast(e) for e in splits])
    return outer_list

class Graph():
    def __init__(self, directed=False):
        self._graph = defaultdict(set)
        self._directed = directed

    def __getitem__(self, node):
        return self._graph[node]

    def __contains__(self, node):
        return node in self._graph

    def add_node(self, node):
        if node in self._graph:
            return
        self._graph[node] = set()

    # Adds connection between two nodes
    def add(self, node1, node2):
        self._graph[node1].add(node2)
        if not self._directed:
            self._graph[node2].add(node1)

    # Tests direct connection between nodes
    def is_connected(self, node1, node2):
        return node1 in self._graph and node2 in self._graph[node1]

    def is_connected_cmp(self, node1, node2):
        # cmp_to_key requires a negative number for less than
        return -1 if self.is_connected(node1, node2) else 1
    
    def _traversal(self, start_node, depth_first = True):
        visited = {start_node}
        stack = [start_node]
        while stack:
            v = stack.pop() if depth_first else stack.pop(0)
            for w in self._graph.get(v, ()):
                if w not in visited:
                    visited.add(w)
                    stack.append(w)
        return visited

    def dfs(self, start_node):
        return self._traversal(start_node)
    
    def bfs(self, start_node):
        return self._traversal(start_node, False)
    
    def find_connected_components(self):
        """
        Return a list of connected components (each as a set of nodes).
        """
        # collect all nodes that appear either as keys or as neighbors
        nodes = set(self._graph.keys())
        for nbrs in self._graph.values():
            nodes.update(nbrs)

        visited = set()
        components = []

        for start in nodes:
            if start in visited:
                continue
            # BFS/DFS from start
            stack = [start]
            comp = set()
            visited.add(start)
            while stack:
                v = stack.pop()
                comp.add(v)
                # neighbors from outgoing edges
                neighbors = set(self._graph.get(v, ()))
                # if directed, also include incoming neighbors to compute weak components
                if self._directed:
                    for u, nbrs in self._graph.items():
                        if v in nbrs:
                            neighbors.add(u)
                for w in neighbors:
                    if w not in visited:
                        visited.add(w)
                        stack.append(w)
            components.append(comp)

        return components

class Grid():
    def __init__(self, grid=[]):
        self._grid = grid

    def __getitem__(self, position):
        if not isinstance(position, tuple):
            return self._grid[position]
        try:
            # Remember that -1 means last element in Python! 
            return self._grid[position[0]][position[1]]
        except IndexError:
            if isinstance(self._grid[0][0], str):
                return ''
            return -1

    def __setitem__(self, position, value):
        self._grid[position[0]][position[1]] = value

    def __len__(self):
        return len(self._grid)

    @property
    def num_rows(self):
        return len(self._grid)

    @property
    def num_cols(self):
        return len(self._grid[0]) if self.num_rows else 0

    @classmethod
    def from_filename(cls, filename: str, typecast=str):
        input = get_input(filename)
        return cls([[typecast(i) for i in l] for l in input])

    @classmethod
    def from_dims(cls, dims=(0,0), default_value='.'):
        return cls([dims[1] * [default_value] for _ in range(dims[0])])

    def get_column(self, col_idx):
        if col_idx < 0 or col_idx >= self.num_cols:
            raise RuntimeError(f'Column index {col_idx} outside range!')
        column = []
        for r in range(self.num_rows):
            column.append(self._grid[r][col_idx])
        return column
