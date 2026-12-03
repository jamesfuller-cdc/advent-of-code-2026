import pandas as pd
import numpy as np

# Generate a roygbiv pattern
pattern = np.repeat("roygbv", 2000)
pattern = "".join(pattern)

df = pd.read_csv("../data/input_02.txt", header=None)
program = df[0].to_list()[0]
print(program)
print(pattern)

# Question 1
def function1 (pattern: str, program: str):
    
    distance = 0
    pattern_clipped = pattern[1:]
    
    for i in range(len(program)):
        index_find = pattern_clipped.find(program[i])
        distance = distance + index_find + 1
        pattern_clipped = pattern_clipped[index_find + 1:]


    return distance

answer1 = function1(pattern, program)
print(answer1)

# Question 2
# Overview of approach:
# If we assign the letters a sortable numeric value, then we can just sort the program letters

# Create a data frame to sort the letters in the program according to the roygbv pattern. Assign the values based on the most distance covered between the previous value
df_sort = pd.DataFrame({
    "letter": ["r", "o", "y", "g", "b", "v"],
    "value": [1, 6, 5, 4, 3, 2]
})
# Convert the iniitial 'program' into a data frame
program_df = pd.DataFrame({
    "letter": list(program)
})

# Merge new program df into the sorting df, then sort values
df2 = (
    program_df
    .merge(df_sort, on = "letter", how = "left")
    .sort_values(by = "value", ascending = True)
)

# collapse df series back into a single string
program2 = "".join(df2["letter"])

# Run the same function from Q1 on this new program2 string
answer2 = function1(pattern, program2)
print(answer2)
 