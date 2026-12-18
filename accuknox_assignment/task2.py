
import requests
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/maroof-mansuri/accuknox_assignment/main/accuknox_assignment/student.json"
response = requests.get(url, timeout=10)

# Check API response
response.raise_for_status()

# Convert response into JSON
data = response.json()

# Extract student information
students = data["students"]

names = [student["name"] for student in students]
scores = [student["score"] for student in students]

# Calculate average
average = sum(scores) / len(scores)

print("Student Scores:")

for student in students:
    print(student["name"], ":", student["score"])

print("\nAverage Score:", round(average, 2))

# Generate bar chart
plt.bar(names, scores, label="Student Scores")

plt.axhline(
    y=average,
    color="red",
    linestyle="--",
    label=f"Average: {average:.2f}"
)

plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Score Analysis")
plt.legend()
plt.tight_layout()

plt.savefig("student_scores.png")
plt.show()
