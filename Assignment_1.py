import simpy
import numpy as np
import matplotlib.pyplot as plt

# SimPy: controls the simulation events/trials
# NumPy: generates the random dice results
# Matplotlib: visualizes the results

# SIMULATION
NUM_ROLLS = 10000

# Store probability after every roll of dice
probability_history = []

# Counter for successful rolls
successful_rolls = 0

# Random_Number Generator
rng = np.random.default_rng()


# DICE ROLLING PROCESS

def roll_dice(env):

    global successful_rolls

    for roll_number in range(1, NUM_ROLLS + 1):

        # Roll two six-sided dice
        dice1 = rng.integers(1, 7)
        dice2 = rng.integers(1, 7)

        # Calculate total
        total = dice1 + dice2

        # Check if total is 7
        if total == 7:
            successful_rolls += 1

        # Calculate current estimated probability
        probability = successful_rolls / roll_number

        probability_history.append(probability)

        # Move simulation to the next event
        yield env.timeout(1)


# CREATE SIMULATION
env = simpy.Environment()

env.process(roll_dice(env))

env.run()


# CALCULATE RESULTS
estimated_probability = successful_rolls / NUM_ROLLS

theoretical_probability = 1 / 6

difference = abs(
    estimated_probability - theoretical_probability
)


# DISPLAY RESULTS
print("======================================")
print("   DICE PROBABILITY SIMULATION")
print("======================================")

print(f"Number of Rolls: {NUM_ROLLS}")

print(f"Successful Rolls (Sum = 7): {successful_rolls}")

print(
    f"Estimated Probability: "
    f"{estimated_probability:.5f}"
)

print(
    f"Theoretical Probability: "
    f"{theoretical_probability:.5f}"
)

print(
    f"Estimated Percentage: "
    f"{estimated_probability * 100:.2f}%"
)

print(
    f"Theoretical Percentage: "
    f"{theoretical_probability * 100:.2f}%"
)

print(
    f"Difference: "
    f"{difference:.5f}"
)


# VISUALIZATION
plt.figure(figsize=(10, 6))

plt.plot(
    range(1, NUM_ROLLS + 1),
    probability_history,
    label="Simulated Probability"
)

plt.axhline(
    theoretical_probability,
    linestyle="--",
    label="Theoretical Probability"
)

plt.title(
    "Monte Carlo Simulation: Probability of Rolling a 7"
)

plt.xlabel("Number of Rolls")

plt.ylabel("Probability")

plt.legend()

plt.grid(True)

plt.show()