# NumPy Data Explorer Project
# Demonstrates NumPy fundamentals and data analysis operations

import numpy as np
import time

print("========== NUMPY DATA EXPLORER ==========\n")

# Step 1: Create Dataset
print("1. Creating NumPy Array Dataset")
data = np.array([
    [12, 45, 67, 23],
    [34, 78, 56, 90],
    [89, 54, 23, 11],
    [67, 34, 98, 45]
])

print("Dataset:\n", data)
print()

# Step 2: Array Information
print("2. Array Information")
print("Shape:", data.shape)
print("Dimensions:", data.ndim)
print("Data Type:", data.dtype)
print()

# Step 3: Indexing
print("3. Indexing Operations")
print("Element at Row 1 Column 2:", data[1,2])
print("Element at Row 3 Column 1:", data[3,1])
print()

# Step 4: Slicing
print("4. Slicing Operations")
print("First Row:", data[0])
print("Second Column:", data[:,1])
print("Sub Matrix:\n", data[1:3,1:3])
print()

# Step 5: Mathematical Operations
print("5. Mathematical Operations")

add_result = data + 10
multiply_result = data * 2
square_result = np.square(data)

print("Add 10:\n", add_result)
print("Multiply by 2:\n", multiply_result)
print("Square Values:\n", square_result)
print()

# Step 6: Axis-wise Operations
print("6. Axis Wise Operations")

row_sum = np.sum(data, axis=1)
column_sum = np.sum(data, axis=0)

print("Row Sum:", row_sum)
print("Column Sum:", column_sum)
print()

# Step 7: Statistical Analysis
print("7. Statistical Operations")

mean_value = np.mean(data)
median_value = np.median(data)
std_value = np.std(data)
max_value = np.max(data)
min_value = np.min(data)

print("Mean:", mean_value)
print("Median:", median_value)
print("Standard Deviation:", std_value)
print("Maximum Value:", max_value)
print("Minimum Value:", min_value)
print()

# Step 8: Reshaping Array
print("8. Reshaping Array")

reshaped_array = data.reshape(2,8)
print("Reshaped Array (2x8):\n", reshaped_array)
print()

# Step 9: Broadcasting
print("9. Broadcasting Example")

vector = np.array([1,2,3,4])
broadcast_result = data + vector

print("Vector:", vector)
print("Broadcasted Result:\n", broadcast_result)
print()

# Step 10: Save NumPy Array
print("10. Saving Dataset")

np.save("datafile.npy", data)
print("Dataset saved as datafile.npy")
print()

# Step 11: Load NumPy Array
print("11. Loading Dataset")

loaded_data = np.load("datafile.npy")
print("Loaded Data:\n", loaded_data)
print()

# Step 12: Performance Comparison
print("12. Performance Comparison")

size = 1000000

# Python List
python_list = list(range(size))
start_time = time.time()

result_list = [x * 2 for x in python_list]

end_time = time.time()
list_time = end_time - start_time

print("Python List Time:", list_time)

# NumPy Array
numpy_array = np.arange(size)
start_time = time.time()

result_numpy = numpy_array * 2

end_time = time.time()
numpy_time = end_time - start_time

print("NumPy Array Time:", numpy_time)
print()

# Step 13: Comparison Result
print("13. Performance Result")

if numpy_time < list_time:
    print("NumPy is faster than Python lists for numerical operations.")
else:
    print("Python lists performed faster in this test.")

print("\n========== PROJECT COMPLETED ==========")