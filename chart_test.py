import matplotlib.pyplot as plt
names = ["Alice", "Bob", "Charlie"]
scores = [88, 74, 91]
plt.bar(names, scores)
plt.title("Scores")
plt.savefig("chart.png")
plt.show()
plt.bar(data["name"], data["score"])
plt.title("Score by Person")
plt.xlabel("Name")
plt.ylabel("Score")
plt.savefig("chart.png")
plt.show()