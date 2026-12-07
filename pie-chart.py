import matplotlib.pyplot as plt
labels = ["Python", "JS", "Java"]
sizes = [50, 30, 20]
plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.title("Language Usage")
plt.show()
