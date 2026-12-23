import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split('\n')
    if not data:
        return
    
    T = int(data[0])
    index = 1
    results = []
    
    for _ in range(T):
        H, W = map(int, data[index].split())
        index += 1
        grid = []
        start = None
        goal = None
        
        for i in range(H):
            row = data[index].strip()
            grid.append(row)
            index += 1
            if 'S' in row:
                start = (i, row.index('S'))
            if 'G' in row:
                goal = (i, row.index('G'))
            index += 1
        
        # BFS
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
        queue = deque([(start[0], start[1], 0)])
        visited = set()
        visited.add(start)
        
        while queue:
            r, c, dist = queue.popleft()
            
            if (r, c) == goal:
                results.append(str(dist))
                break
                
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W:
                    if grid[nr][nc] != '#' and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        queue.append((nr, nc, dist + 1))
        else:
            results.append(str(-1))
    
    # Output all results
    print('\n'.join(results))

if __name__ == "__main__":
    main()
