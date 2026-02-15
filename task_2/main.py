def get_cats_info(path: str) -> list:
    """
    Reads the file with cat information and returns a list of dictionaries.

    :param path: Path to the text file with cat data.
    :return: A list of dictionaries with keys "id", "name", "age".
    """
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cats.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    print(f"Invalid line in file: '{line}'")

    except FileNotFoundError:
        print(f"File not found: {path}")

    return cats


if __name__ == "__main__":
    cats_info = get_cats_info("task_2/cats_file.txt")
    print(cats_info)
