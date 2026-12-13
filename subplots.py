import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot([1, 2, 3], [4, 5, 6])
axes[0].set_title("Line")
axes[1].bar(["A", "B", "C"], [3, 5, 2])
axes[1].set_title("Bar")
plt.tight_layout()
plt.show()
