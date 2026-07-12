import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Read CSV File
# ==========================
df = pd.read_csv("Student.csv")

# ==========================
# Display Dataset
# ==========================
print("=" * 50)
print("STUDENT PERFORMANCE ANALYSIS")
print("=" * 50)

print("\n===== Dataset =====")
print(df)

print("\n===== First 2 Rows =====")
print(df.head(2))

print("\n===== Last 2 Rows =====")
print(df.tail(2))

print("\n===== Dataset Information =====")
df.info()

print("\n===== Summary Statistics =====")
print(df.describe())

# ==========================
# Basic Data Analysis
# ==========================
print("\n===== Average Marks =====")
print("Average Maths Marks   :", df["Maths"].mean())
print("Average Science Marks :", df["Science"].mean())
print("Average English Marks :", df["English"].mean())

print("\n===== Highest & Lowest Maths Marks =====")
print("Highest Maths Marks :", df["Maths"].max())
print("Lowest Maths Marks  :", df["Maths"].min())

# ==========================
# Filtering
# ==========================
print("\n===== Students with Maths Marks > 85 =====")
print(df[df["Maths"] > 85])

# ==========================
# Sorting
# ==========================
print("\n===== Students Sorted by Maths Marks (Highest to Lowest) =====")
print(df.sort_values("Maths", ascending=False))

# ==========================
# Bar Chart
# ==========================
plt.figure(figsize=(8, 5))

plt.bar(df["Name"], df["Maths"])

plt.title("Maths Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Maths Marks")

plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# ==========================
# Scatter Plot
# ==========================
plt.figure(figsize=(8, 5))

plt.scatter(df["Maths"], df["Science"])

# Display student names
for i in range(len(df)):
    plt.text(df["Maths"][i], df["Science"][i], df["Name"][i])

plt.title("Maths vs Science")
plt.xlabel("Maths Marks")
plt.ylabel("Science Marks")

plt.savefig("scatter_plot.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# ==========================
# Heatmap
# ==========================
plt.figure(figsize=(6, 5))

data = df[["Maths", "Science", "English"]]

plt.imshow(data, aspect="auto")

plt.colorbar(label="Marks")

plt.title("Student Marks Heatmap")

plt.xticks([0, 1, 2], ["Maths", "Science", "English"])
plt.yticks(range(len(df)), df["Name"])

plt.savefig("heatmap.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

print("\n===== Insights =====")
print("1. Priya scored the highest marks in Maths.")
print("2. Rahul scored the lowest marks in Maths.")
print("3. Students with higher Maths marks generally performed well in Science.")
print("4. The heatmap indicates that most students performed consistently across all subjects.")

print("\nProject Completed Successfully!")