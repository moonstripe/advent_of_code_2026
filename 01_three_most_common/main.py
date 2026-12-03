import math
import csv
# Get Actual Nums (nums.tsv)
nums = []

with open('01_three_most_common/nums.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    header = next(reader)  # Optional: skips the header row
    for row in reader:
        print(row)
        nums.append(int(row[0]))  # Access columns by index, e.g., row[0]

# most frequent, multiply top three
num_by_freq = {}

for num in nums:
    try:
        num_by_freq[num] += 1
    except KeyError:
        num_by_freq[num] = 1

sorted_num_by_freq_1 = sorted(num_by_freq.items(), key=lambda item: item[1], reverse=True)

result_1 = math.prod([x[0] for x in sorted_num_by_freq_1[0:3]])

print(f"most frequent, multiplied together: {result_1}")

sorted_num_by_freq_2 = sorted(num_by_freq.items(), key=lambda item: item[1], reverse=False)

result_2 = math.prod([x[0] for x in sorted_num_by_freq_2[0:3]])

print(f"least frequent, multiplied together: {result_2}")

