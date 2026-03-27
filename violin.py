import matplotlib.pyplot as plt

data = [
    [10,20,30,40],
    [15,25,35,45],
    [20,30,40,50]
]

plt.violinplot(data)

plt.title("Multiple Violin Plot")
plt.xlabel("Groups")
plt.ylabel("Values")

plt.show()