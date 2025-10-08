

class Agent:
    def __init__(self, name, symbol='A'):
        self.name = name
        self.position = (0, 0)  # Starting position
        self.symbol = symbol
        self.goal = (0, 0)     
        self.state = 'idle' 

    def set_goal(self, goal):
        self.goal = goal
        if self.position != self.goal:
            self.state = 'active'

    def move(self, grid_size, obstacles):
        if self.state != 'active':
            return
    
        x, y = self.position
        gx, gy = self.goal

        # List of possible moves: up, down, left, right
        candidates = []

        if x < gx:
            candidates.append((x + 1, y))
        elif x > gx:
            candidates.append((x - 1, y))

        if y < gy:
            candidates.append((x, y + 1))
        elif y > gy:
            candidates.append((x, y - 1))
            

        # Add alternative directions (in case primary ones are blocked)
        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy
            if (nx, ny) not in candidates:
                candidates.append((nx, ny))

        # Filter out-of-bounds and obstacle positions
        valid_moves = [
            (nx, ny) for (nx, ny) in candidates
            if 0 <= nx < grid_size and 0 <= ny < grid_size and (nx, ny) not in obstacles
        ]

        if valid_moves:
            # Pick the first valid move (closest in direction to goal)
            self.position = valid_moves[0]
            
        if self.position == self.goal:
            self.state = 'arrived'
        
# In your GridWorld class
class GridWorld:
    def __init__(self, size=5, obstacles=None):
        self.size = size
        self.agents = []
        self.obstacles = obstacles if obstacles else []

    def add_agent(self, agent):
        self.agents.append(agent)

    def step(self):
        for agent in self.agents:
            if agent.state == 'active':
                agent.move(self.size, self.obstacles)

    def display(self):
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        
        for agent in self.agents:
            print(f"{agent.name} at {agent.position}, state: {agent.state}")

        for ox, oy in self.obstacles:
            grid[oy][ox] = '#'

        for agent in self.agents:
            x, y = agent.position
            grid[y][x] = agent.symbol

        for row in grid:
            print(' '.join(row))
        print()



env = GridWorld(size=5, obstacles=[(2,2), (3,2)])

a = Agent("Alpha", symbol='A')
a.position = (0, 0)
a.set_goal((4, 4))
env.add_agent(a)


#b = Agent("Beta", symbol='B')
#b.position = (0, 1)
#b.set_goal((4, 3))
#env.add_agent(b)

for step in range(11):
    print(f"Step {step + 1}")
    env.step()
    env.display()
