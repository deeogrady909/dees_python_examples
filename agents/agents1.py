import random

# Define the Environment
class GridWorld:
    def __init__(self, size=5):
        self.size = size
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def step(self):
        for agent in self.agents:
            agent.move(self.size)

    def display(self):
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        for agent in self.agents:
            x, y = agent.position
            grid[y][x] = agent.symbol
        for row in grid:
            print(' '.join(row))
        print()


# Define the Agent
class Agent:
    def __init__(self, name, symbol='A'):
        self.name = name
        self.position = (0, 0)  # Starting position
        self.symbol = symbol

    def move(self, grid_size):
        x, y = self.position
        dx, dy = random.choice([(0,1), (1,0), (0,-1), (-1,0)])  # up, right, down, left
        new_x = max(0, min(grid_size - 1, x + dx))
        new_y = max(0, min(grid_size - 1, y + dy))
        self.position = (new_x, new_y)


# Example usage
env = GridWorld(size=5)

# Add multiple agents
env.add_agent(Agent("Alpha", symbol='A'))
env.add_agent(Agent("Beta", symbol='B'))

# Run simulation
for step in range(5):
    print(f"Step {step + 1}")
    env.step()
    env.display()

