import pygame
import random
import sys
import time

# --- Constants ---
GRID_SIZE = 10
CELL_SIZE = 50
WINDOW_SIZE = GRID_SIZE * CELL_SIZE
FPS = 5

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
OBSTACLE_COLOR = (100, 100, 100)
AGENT_COLORS = [(255, 0, 0), (0, 0, 255), (0, 200, 0)]

# --- Environment ---
class GridWorld:
    def __init__(self, size=GRID_SIZE):
        self.size = size
        self.agents = []
        self.obstacles = {(3, 3), (4, 3), (5, 3)}

    def add_agent(self, agent):
        self.agents.append(agent)

    def step(self):
        occupied = {a.position for a in self.agents}
        for agent in self.agents:
            if agent.state == 'arrived':
                agent.state = 'waiting'
                agent.wait_timer = 2
            elif agent.state == 'waiting':
                agent.wait_timer -= 1
                if agent.wait_timer <= 0:
                    agent.state = 'idle'
            elif agent.state == 'idle':
                while True:
                    new_goal = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
                    if new_goal != agent.position and new_goal not in self.obstacles:
                        agent.set_goal(new_goal)
                        break
            if agent.state == 'active':
                others = occupied - {agent.position}
                agent.move(self.size, self.obstacles, others)
        return

# --- Agent ---
class Agent:
    def __init__(self, name, position, symbol='A'):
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

        valid_moves = [
            (nx, ny) for (nx, ny) in candidates
            if 0 <= nx < grid_size and 0 <= ny < grid_size
            and (nx, ny) not in obstacles
            and (nx, ny) not in other_agents
        ]

        if valid_moves:
            self.position = valid_moves[0]
        if self.position == self.goal:
            self.state = 'arrived'

# --- Visualization ---
def draw_grid(screen, env):
    screen.fill(WHITE)
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, BLACK, rect, 1)

    for (ox, oy) in env.obstacles:
        rect = pygame.Rect(ox * CELL_SIZE, oy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, OBSTACLE_COLOR, rect)

    for i, agent in enumerate(env.agents):
        ax, ay = agent.position
        rect = pygame.Rect(ax * CELL_SIZE, ay * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, AGENT_COLORS[i % len(AGENT_COLORS)], rect)

# --- Main ---
def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Agent Simulation")
    clock = pygame.time.Clock()

    env = GridWorld()
    env.add_agent(Agent("Alpha", (0, 0)))
    env.add_agent(Agent("Beta", (9, 9)))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        env.step()
        draw_grid(screen, env)
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()

