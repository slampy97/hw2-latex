from latex.table_generation import generate_table


def generate_tech(table_data):
    table_tex = generate_table(table_data)
    return (
        "\\documentclass{article}\n"
        "\\begin{document}\n\n"
        f"{table_tex}\n"
        "\\end{document}\n"
    )

def generate_image(image_path: str, width: str = "0.6\\textwidth") -> str:
    return (
        "\\begin{center}\n"
        f"\\includegraphics[width={width}]{{{image_path}}}\n"
        "\\end{center}\n"
    )

def generate_tex_with_table_and_image(table_data, image_path: str) -> str:
    table_tex = generate_table(table_data)
    image_tex = generate_image(image_path)

    return (
        "\\documentclass{article}\n"
        "\\usepackage{graphicx}\n"
        "\\begin{document}\n\n"
        f"{table_tex}\n"
        f"{image_tex}\n"
        "\\end{document}\n"
    )


if __name__ == "__main__":
    with open("../artifacts/artifact.tex", "w") as f:
        table_data = [
            ["viktor", "derkunskii", "husband"],
            ["nataliia", "derkunskaya", "wife"],
        ]
        f.write(generate_tech(table_data))
