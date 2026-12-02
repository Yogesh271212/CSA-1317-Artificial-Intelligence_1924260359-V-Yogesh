# P38: Reinforcement Learning Agent (Q-Learning) for a Basic 1D Environment
# Environment: States 0 to 5. Agent starts at State 0 and tries to reach Goal State 5.

import numpy as np
import random

NUM_STATES = 6
ACTIONS = [0, 1]  # 0 = Move Left, 1 = Move Right
GOAL_STATE = 5

# Initialize Q-table with zeros
Q = np.zeros((NUM_STATES, len(ACTIONS)))

# Hyperparameters
alpha = 0.1       # Learning rate
gamma = 0.9       # Discount factor
epsilon = 0.2     # Exploration rate
episodes = 200

random.seed(42)

for _ in range(episodes):
    state = 0
    while state != GOAL_STATE:
        # Epsilon-greedy action selection
        if random.random() < epsilon:
            action = random.choice(ACTIONS)
        else:
            action = int(np.argmax(Q[state]))

        # Environment transition
        if action == 1:
            next_state = min(NUM_STATES - 1, state + 1)
        else:
            next_state = max(0, state - 1)

        # Reward function
        reward = 10 if next_state == GOAL_STATE else -1

        # Q-Learning update rule
        best_next_q = np.max(Q[next_state])
        Q[state, action] += alpha * (reward + gamma * best_next_q - Q[state, action])

        state = next_state

print("Trained Q-Table (Columns: Left, Right):")
print(np.round(Q, 2))

# Test learned policy from State 0
state = 0
path = [state]
while state != GOAL_STATE:
    action = int(np.argmax(Q[state]))
    state = min(NUM_STATES - 1, state + 1) if action == 1 else max(0, state - 1)
    path.append(state)

print("\nOptimal Path Learned by Agent:", " -> ".join(map(str, path)))
