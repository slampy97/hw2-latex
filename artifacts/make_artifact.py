import subprocess
from latex import generate_tex_with_table_and_image


def main():
    table_data = [
        ["viktor", "derkunskii", "husband"],
        ["nataliia", "derkunskaya", "wife"],
    ]

    image_path = "real_world_examples.jpg"

    tex = generate_tex_with_table_and_image(table_data, image_path)

    with open("artifact1-2.tex", "w", encoding="utf-8") as f:
        f.write(tex)

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "artifact1-2.tex"], check=True)


if __name__ == "__main__":
    main()