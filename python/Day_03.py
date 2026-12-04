import numpy as np
import pandas as pd

df_raw = pd.read_csv("../data/input_03.txt", header=None)

df_chars = df_raw[0].str.split("")
df = (
    df_chars
    .apply(pd.Series) # convert each character into a column
    .drop(columns=[0]) # drop first column (which is blank for some reason)
    .iloc[:, :-1] # drop last column (which is blank for some reason)
)
print(df.head())

matrix = df.to_numpy()
print(matrix.shape)


# Question 1
def function1(matrix):

    n_rows = matrix.shape[0]
    n_cols = matrix.shape[1]
    df_squares = pd.DataFrame(columns=["xmin", "ymax", "xmax", "ymin", "length"])
    
    # Go row by row and column by column, and count the number of squares that have that cell as the top-left corner
    for row in range(n_rows-1):
        for col in range(n_cols-1):

            # only continue if value of current cell is "#"
            if matrix[row, col] == "#":

                # find max possible square size
                max_width = n_rows - row
                max_height = n_cols - col
                max_length = min(max_width, max_height)

                # Iterate across all possible square sizes, and check for presence of "#" at each corner
                for length in range(1, max_length):
                    
                    # If all 4 corners are "#", then add to the df_squares dataframe
                    if (matrix[row, col + length] == "#" and
                        matrix[row + length, col] == "#" and
                        matrix[row + length, col + length] == "#"):

                        df_squares = pd.concat([df_squares, pd.DataFrame({
                            "xmin": [col],
                            "ymax": [row],
                            "xmax": [col + length],
                            "ymin": [row + length],
                            "length": [length]
                        })], ignore_index=True)

    return df_squares

df_answer1 =function1(matrix)
answer1 = df_answer1.shape[0] # Number of rows in the df_squares dataframe is the answer to Q1
print(answer1)


# Question 2
# I can keep answer1 as part of the answer to Q2, but need to find the additional squares that are rotated
def squares_rotated(matrix):
    
    n_rows = matrix.shape[0]
    n_cols = matrix.shape[1]
    df_squares = pd.DataFrame(columns=["top_row", "top_col", "offset_a", "offset_b"])

    # Go row by row and column by column
    for row in range(n_rows-1):
        for col in range(n_cols-1):

            # Only continue if value of current cell is "#"
            if matrix[row, col] == "#": # matrix[row, col] is the "top" position of the rotated square

                top = matrix[row, col] # this is the potential "top" corner
                # Find potential "right" corners and continue if they are "#"
                # potential "right" corners are anything in the matrix area to the right and below the "top" corner
                matrix_sub = matrix[row + 1:n_rows, col+1:n_cols]
                for row_sub in range(matrix_sub.shape[0]-1):
                    for col_sub in range(matrix_sub.shape[1]-1):

                        # For a potential, "right" corner, check if it is "#", then identify the offset values
                        if matrix_sub[row_sub, col_sub] == "#":
                            offset_a = col_sub + 1 # horizontal offset from "top" to "right"
                            offset_b = row_sub + 1 # vertical offset from "top" to "right"

                            # Use the offset values to identify the potential "bottom" and "left" corners
                            # Continue only if potential bottom's row and left's column are in bounds of the matrix
                            ymax = row + offset_b + offset_a #theoretical row number of the bottom corner
                            xmin = col - offset_b # theoretical column number of the left corner
                            if (ymax <= n_rows-1) and (xmin >=0):
                        
                                bottom = matrix[row + offset_b + offset_a, col + offset_a - offset_b]
                                left = matrix[row + offset_a, col - offset_b]
                                if (bottom == "#" and left == "#"):
                                    df_squares = pd.concat([df_squares, pd.DataFrame({
                                        "top_row": [row],
                                        "top_col": [col],
                                        "offset_a": [offset_a],
                                        "offset_b": [offset_b]
                                    })], ignore_index=True)

    return df_squares

df_answer2 = squares_rotated(matrix)
print(df_answer2.head())
sub_answer2 = df_answer2.shape[0] # Number of rows in the df_squares dataframe is the answer to Q2
answer2 = answer1 + sub_answer2
print(answer2)