import matplotlib.pyplot as plt
labels = ["Q1", "Q2", "Q3"]
a = [10, 15, 20]
b = [5, 10, 10]
plt.bar(labels, a, label="A")
plt.bar(labels, b, bottom=a, label="B")
plt.legend()
plt.title("Stacked Bar")
plt.show()
