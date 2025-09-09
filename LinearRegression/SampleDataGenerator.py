import random
import csv

# generate a random x value
def xGenerator(minValue, maxValue):
    return random.uniform(minValue, maxValue)

# generate a random y value (tweak the noise level for less obvious correlation lol)
def yGenerator(x, m=2.5, b=7, noise_level=50):
    noise = random.uniform(-noise_level, noise_level)
    return m * x + b + noise

# insert multiple points into a CSV file
def inserter(path, num_points, x_min, x_max):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["x", "y"])  # header

        for _ in range(num_points):
            x = xGenerator(x_min, x_max)
            y = yGenerator(x)
            writer.writerow([x, y])

    print(f"{num_points} points written to {path}")

inserter("SampleData.csv", num_points=100, x_min=0, x_max=100)
