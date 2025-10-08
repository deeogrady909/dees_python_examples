import random

class GridWorld:
    def __init__(self, size=5):
        self.size = size
        self.agents = []
        self.obstacles = {(2, 2), (3, 2)}
        self.message_board = []

    def add_agent(self, agent):
        agent.env = self  # Give agent access to the world and message board
        self.agents.append(agent)

    def step(self):
        self.message_board = []  # Clear messages at each step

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
                agent.read_messages()
                # Prevent duplicate goals based on messages
                while True:
                    new_goal = (
                        random.randint(0, self.size - 1),
                        random.randint(0, self.size - 1)
                    )
                    if (new_goal != agent.position and
                        new_goal not in self.obstacles and
                        new_goal not in existing_goals and
                        new_goal not in agent.known_goals):
                        agent.set_goal(new_goal)
                        agent.send_message({'type': 'goal', 'from': agent.name, 'goal': new_goal})
                        existing_goals.add(new_goal)
                        break

            if agent.state == 'active':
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
        self.env = None  # To be set when added to GridWorld
        self.known_goals = set()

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

        if x < gx:
            candidates.append((x + 1, y))
        elif x > gx:
            candidates.append((x - 1, y))

        if y < gy:
            candidates.append((x, y + 1))
        elif y > gy:
            candidates.append((x, y - 1))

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

    def send_message(self, msg):
        self.env.message_board.append(msg)

    def read_messages(self):
        self.known_goals.clear()
        for msg in self.env.message_board:
            if msg['type'] == 'goal' and msg['from'] != self.name:
                self.known_goals.add(msg['goal'])


# --- Example Usage ---
if __name__ == "__main__":
    env = GridWorld(size=5)
    env.add_agent(Agent("Alpha", symbol='A'))
    env.add_agent(Agent("Beta", position=(4, 4), symbol='B'))

    for step in range(15):
        print(f"Step {step + 1}")
        env.step()
        env.display()

