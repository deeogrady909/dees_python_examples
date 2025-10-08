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


# Base Agent
class Agent:
    def __init__(self, name, symbol='A'):
        self.name = name
        self.position = (0, 0)
        self.symbol = symbol

    def move(self, grid_size):
        dx, dy = random.choice([(0,1), (1,0), (0,-1), (-1,0)])
        x, y = self.position
        new_x = max(0, min(grid_size - 1, x + dx))
        new_y = max(0, min(grid_size - 1, y + dy))
        self.position = (new_x, new_y)


# Goal-Seeking Agent
class GoalSeekingAgent(Agent):
    def __init__(self, name, goal, symbol='G'):
        super().__init__(name, symbol)
        self.goal = goal

    def move(self, grid_size):
        x, y = self.position
        gx, gy = self.goal

        # Move one step closer to the goal
        if x < gx:
            x += 1
        elif x > gx:
            x -= 1

        if y < gy:
            y += 1
        elif y > gy:
            y -= 1

        self.position = (x, y)


# Simulation
env = GridWorld(size=5)

# Add a random agent and a goal-seeking agent
env.add_agent(Agent("Random", symbol='R'))
env.add_agent(GoalSeekingAgent("Goalie", goal=(4, 4), symbol='G'))

# Run the simulation
for step in range(8):
    print(f"Step {step + 1}")
    env.step()
    env.display()

