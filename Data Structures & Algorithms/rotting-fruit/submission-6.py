class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh_count = 0
        queue = deque()
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        # initialize queue and counters for bfs (multiple starting points)
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh_count += 1

        minutes = 0
        while queue and fresh_count > 0:
            for _ in range(len(queue)):
                row, col = queue.popleft()

                for row_direction, col_direction in directions:
                    new_row = row + row_direction
                    new_col = col + col_direction
                    
                    # continue unless new index has fresh fruit
                    if (new_row < 0 or new_col < 0 or
                    new_row >= rows or new_col >= cols or
                    grid[new_row][new_col] != 1):
                        continue
                    
                    grid[new_row][new_col] = 2
                    fresh_count -= 1
                    queue.append((new_row, new_col))
            minutes += 1

        return minutes if fresh_count == 0 else -1
