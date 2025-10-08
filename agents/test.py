import random

class GridWorld:
    def __init__(self, size=5):
        self.size = size
        self.agents = []
        self.obstacles = {(2, 2), (3, 2)}  # Example obstacles

    def add_agent(self, agent):
        self.agents.append(agent)

    def step(self):
        occupied = {a.position for a in self.agents}
        existing_goals = {a.goal for a in self.agents if a.state in ('active', 'idle')}

        for agent in self.agents:
            if agent.state == 'arrived':
                agent.state = 'waiting'
                agent.wait_timer = 2

            elif agent.state == 'waiting':
                agent.wait_timer -= 1
                if agent.wait_timer <= 0:
                    agent.state = 'idle'

            elif agent.state == 'idle':
                # Prevent duplicate goals
                while True:
                    new_goal = (
                        random.randint(0, self.size - 1),
                        random.randint(0, self.size - 1)
                    )
                    if (new_goal != agent.position and
                        new_goal not in self.obstacles and
                        new_goal not in existing_goals):
                        agent.set_goal(new_goal)
                        existing_goals.add(new_goal)
                        break

            if agent.state == 'active':
                # Let agent move, avoiding others
                others = occupied - {agent.position}
                agent.move(self.size, self.obstacles, others)

    def display(self):
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        for x, y in self.obstacles:
            grid[y][x] = '#'
        for agent in self.agents:
            x, y = agent.position
            grid[y][x] = agent.symbol
        for row in grid:
            print(' '.join(row))
        print()
        for agent in self.agents:
            print(f"{agent.name} @ {agent.position}, goal: {agent.goal}, state: {agent.state}")
        print()


class Agent:
    def __init__(self, name, position=(0, 0), symbol='A'):
        self.name = name
        self.position = position
        self.goal = position
        self.symbol = symbol
        self.state = 'idle'
        self.wait_timer = 0

    def set_goal(self, goal):
        self.goal = goal
        self.state = 'active'

    def move(self, grid_size, obstacles, other_agents):
        if self.position == self.goal:
            self.state = 'arrived'
            return

        x, y = self.position
        gx, gy = self.goal
        candidates = []

        # Preferential directions
        if x < gx:
            candidates.append((x + 1, y))
        elif x > gx:
            candidates.append((x - 1, y))

        if y < gy:
            candidates.append((x, y + 1))
        elif y > gy:
            candidates.append((x, y - 1))

        # Fallback directions to avoid deadlock
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if (nx, ny) not in candidates:
                candidates.append((nx, ny))

        for nx, ny in candidates:
            if (0 <= nx < grid_size and
                0 <= ny < grid_size and
                (nx, ny) not in obstacles and
                (nx, ny) not in other_agents):
                self.position = (nx, ny)
                break

        if self.position == self.goal:
            self.state = 'arrived'


# --- Example Usage ---
if __name__ == "__main__":
    env = GridWorld(size=5)
    env.add_agent(Agent("Alpha", symbol='A'))
    env.add_agent(Agent("Beta", position=(4, 4), symbol='B'))

    for step in range(30):
        print(f"Step {step + 1}")
        env.step()
        env.display()

