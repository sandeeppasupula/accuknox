
import requests
import matplotlib.pyplot as plt

# Assumptions:
# - Since there is no public student marks API here, using dummy student score data if request fails.
# - Scores are out of 100 and plotted as a basic bar chart.

endpoint = "https://httpbin.org/json"

try:
    r = requests.get(endpoint, timeout=3)
    _ = r.json()
    # Using sample marks list because httpbin doesn't contain student test scores
    students = [
        {"name": "Sandeep", "score": 82},
        {"name": "Tarun", "score": 75},
        {"name": "Neha", "score": 89},
        {"name": "Pranav", "score": 71},
    ]
except Exception:
    students = [
        {"name": "Sandeep", "score": 82},
        {"name": "Tarun", "score": 75},
        {"name": "Neha", "score": 89},
        {"name": "Pranav", "score": 71},
    ]

x_labels = []
y_vals = []
total = 0

for s in students:
    x_labels.append(s["name"])
    y_vals.append(s["score"])
    total = total + s["score"]

avg = total / len(y_vals)
print("Average Score:", avg)

plt.bar(x_labels, y_vals)
plt.xlabel("Student")
plt.ylabel("Test Score")
plt.title("Test Scores Bar Chart")
plt.savefig("bar_chart.png")
plt.show()