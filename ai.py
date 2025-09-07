# BFS / pathfinding logic
from collections import deque
import random

class SnakeAI:
    def __init__(self, grid_width, grid_height):
        self.grid_width = grid_width
        self.grid_height = grid_height

        self.directions = [
            (0, -1),  # UP
            (1, 0),   # RIGHT
            (0, 1),   # DOWN
            (-1, 0),  # LEFT
        ]
        self.direction_names = ['UP', 'RIGHT', 'DOWN', 'LEFT']
        self.max_search_depth = 1000
        self.safety_margin = 3
        self.search_count = 0
        self.cache = {}
        
        # 简单的防循环机制
        self.last_directions = deque(maxlen=4)  # 记录最近4个方向

    def get_next_direction(self, snake_head, snake_body, food_position):
        snake_body_list = list(snake_body)
        
        # 1. 首先尝试找到去食物的路径
        obstacles = set(snake_body_list[1:]) if len(snake_body_list) > 1 else set()
        path_to_food = self.bfs_path(snake_head, food_position, obstacles)

        if path_to_food and len(path_to_food) > 1:
            next_pos = path_to_food[1]
            direction = (next_pos[0] - snake_head[0], next_pos[1] - snake_head[1])
            
            # 检查这个移动是否安全
            if self.is_safe_move(next_pos, snake_body):
                # 只有在蛇很长时才检查死胡同，短蛇可以冒险
                if len(snake_body_list) < 10 or not self.would_lead_to_dead_end(next_pos, snake_body):
                    self.record_direction(direction)
                    return direction
        
        # 2. 如果没有直接路径，使用智能策略
        direction = self.smart_strategy(snake_head, food_position, snake_body)
        self.record_direction(direction)
        return direction

    def bfs_path(self, start, goal, obstacles):
        if start == goal:
            return [start]
        
        # initializing:
        queue = deque([(start, [start])])
        visited = set([start])

        while queue:
            current, path = queue.popleft()

            for neighbor in self.get_neighbors(current, obstacles):
                if neighbor == goal:
                    return path + [neighbor]

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        return None

    def is_safe_move(self, next_pos, snake_body):
        x, y = next_pos
        # check if the next position is in the grid
        if not (0 <= x < self.grid_width and 0 <= y < self.grid_height):
            return False

        # Convert snake_body to list if it's a deque
        snake_body_list = list(snake_body)
        
        # check collision with snake body
        if next_pos in snake_body_list:
            return False
        
        return True

    def smart_strategy(self, snake_head, food_position, snake_body):
        """智能策略：平衡追求食物和避免死胡同"""
        snake_body_list = list(snake_body)
        best_direction = None
        best_score = float('-inf')
        
        for dx, dy in self.directions:
            next_pos = (snake_head[0] + dx, snake_head[1] + dy)
            
            # 检查移动是否安全
            if self.is_safe_move(next_pos, snake_body):
                # 计算到食物的距离（越小越好，权重更高）
                distance = abs(next_pos[0] - food_position[0]) + abs(next_pos[1] - food_position[1])
                score = -distance * 2  # 距离权重提高
                
                # 计算周围可用空间（越大越好）
                space_score = self.calculate_space_around(next_pos, snake_body)
                score += space_score * 0.3  # 降低空间权重
                
                # 避免角落（角落容易死胡同）
                corner_penalty = 0
                if (next_pos[0] == 0 or next_pos[0] == self.grid_width - 1) and \
                   (next_pos[1] == 0 or next_pos[1] == self.grid_height - 1):
                    corner_penalty = -5  # 降低角落惩罚
                score += corner_penalty
                
                # 只有在蛇很长时才检查死胡同
                if len(snake_body_list) >= 8 and self.would_lead_to_dead_end(next_pos, snake_body):
                    score -= 15  # 降低死胡同惩罚
                
                # 添加一些随机性，避免总是选择相同方向
                score += random.uniform(-0.5, 0.5)  # 降低随机性
                
                # 如果这个方向最近使用过，降低得分
                if (dx, dy) in self.last_directions:
                    score -= 3  # 降低重复惩罚
                
                if score > best_score:
                    best_score = score
                    best_direction = (dx, dy)
        
        # 如果没有安全移动，选择任何不撞墙的移动
        if best_direction is None:
            for dx, dy in self.directions:
                next_pos = (snake_head[0] + dx, snake_head[1] + dy)
                x, y = next_pos
                if (0 <= x < self.grid_width and 0 <= y < self.grid_height and 
                    next_pos not in snake_body_list):
                    return (dx, dy)
        
        return best_direction if best_direction else self.directions[0]

    def record_direction(self, direction):
        """记录方向使用历史"""
        self.last_directions.append(direction)

    def would_cause_loop(self, direction):
        """检查选择的方向是否会造成循环"""
        # 如果最近4个方向中有3个是相同的，认为可能造成循环
        if len(self.last_directions) >= 3:
            recent_directions = list(self.last_directions)[-3:]
            if recent_directions.count(direction) >= 3:
                return True
        return False

    def would_lead_to_dead_end(self, pos, snake_body):
        """检查移动到该位置是否会进入死胡同"""
        snake_body_list = list(snake_body)
        
        # 模拟蛇移动到这个位置
        new_snake_body = snake_body_list.copy()
        new_snake_body.insert(0, pos)
        if len(new_snake_body) > len(snake_body_list):
            new_snake_body.pop()  # 移除尾巴
        
        # 检查从新位置能到达的空间大小
        available_space = self.count_free_space(pos, set(new_snake_body[1:]))
        
        # 根据蛇的长度调整死胡同阈值
        threshold = max(3, len(snake_body_list) // 3)
        return available_space < threshold

    def calculate_space_around(self, pos, snake_body):
        """计算位置周围的可用空间"""
        snake_body_list = list(snake_body)
        space_count = 0
        
        # 检查周围8个方向
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                check_pos = (pos[0] + dx, pos[1] + dy)
                x, y = check_pos
                if (0 <= x < self.grid_width and 0 <= y < self.grid_height and 
                    check_pos not in snake_body_list):
                    space_count += 1
        
        return space_count

    def get_neighbors(self, pos, obstacles):
        neighbors = []
        x, y = pos
        for dx, dy in self.directions: 
            next_x = x + dx
            next_y = y + dy

            # check if the next position is in the grid
            if 0 <= next_x < self.grid_width and 0 <= next_y < self.grid_height:
                next_pos = (next_x, next_y)
                # check if the next position is not an obstacle
                if next_pos not in obstacles:
                    neighbors.append(next_pos)
        return neighbors

    def count_free_space(self, start, obstacles):
        """计算从起始位置可以到达的空闲空间数量"""
        visited = set()
        queue = deque([start])
        visited.add(start)
        
        while queue:
            current = queue.popleft()
            for neighbor in self.get_neighbors(current, obstacles):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return len(visited)