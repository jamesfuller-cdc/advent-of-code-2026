import pandas as pd
import math

# Read the input file into a DataFrame
df = pd.read_table('../data/input_01.txt', header = None)

# Answer to Part 1
list1 = (
    df[0]
    .value_counts()
    .sort_values(ascending=False)
    .head(3)
    .index
    .to_list()

)
answer1 = math.prod(list1)
print(answer1)


# Answer to Part 2
list2 = (
    df[0]
    .value_counts()
    .sort_values(ascending=True)
    .head(3)
    .index
    .to_list()

)
answer2 = math.prod(list2)
print(answer2)