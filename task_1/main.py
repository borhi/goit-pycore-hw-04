def total_salary(path: str) -> tuple:
    """
    Analyzes the salary file and returns the total and average salary.

    :param path: Path to the text file with salaries.
    :return: A tuple (total_salary, average_salary).
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            salaries = []
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    _, salary = line.split(",")
                    salaries.append(float(salary))
                except ValueError:
                    print(f"Invalid line in file: '{line}'")

        if not salaries:
            print("File does not contain valid salary data.")
            return (0, 0)

        total = sum(salaries)
        average = total / len(salaries)
        return (total, average)

    except FileNotFoundError:
        print(f"File not found: {path}")
        return (0, 0)


if __name__ == "__main__":
    total, average = total_salary("task_1/salary_file.txt")
    print(f"Total salary: {total}, Average salary: {average}")
