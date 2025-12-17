def generate_table(table_data):
    if table_data is None:
        return ""

    n = len(table_data)
    if n == 0:
        return ""

    m = len(table_data[0])
    if m == 0:
        return ""

    c_number = "c" * m
    result = f"\\begin{{tabular}}{{{c_number}}}\n"

    for i in range(n):
        current_table_row = ""
        for j in range(m):
            if j != m - 1:
                current_table_row += str(table_data[i][j]) + " & "
            else:
                current_table_row += str(table_data[i][j]) + " \\\\\n"
        result += current_table_row

    result += "\\end{tabular}\n"
    return result
