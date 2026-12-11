import matplotlib.pyplot as plt
import numpy as np
data = [np.random.randn(100) for _ in range(3)]
plt.boxplot(data, labels=["A", "B", "C"])
plt.title("Box Plot")
plt.show()
