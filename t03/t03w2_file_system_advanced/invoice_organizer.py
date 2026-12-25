import os

INVOICES_DIR = "./invoices"


def list_files(directory):
    invoices = os.listdir(directory)
    return invoices


def extract_month(filename):
    parts = filename.split("_")
    if len(parts) < 3:
        print("Invalid filename, doesn't contain two underscores")
        return None
    month = parts[2].split(".")[0]
    return month


def make_folder(month):
    month_folder = os.path.join(INVOICES_DIR, month)
    if not os.path.isdir(month_folder):
        os.mkdir(month_folder)


def move_file(filename, month):
    old_path = os.path.join(INVOICES_DIR, filename)
    new_path = os.path.join(INVOICES_DIR, month, filename)
    os.rename(old_path, new_path)


def main():
    invoices = list_files(INVOICES_DIR)
    for filename in invoices:
        month = extract_month(filename)
        if month is None:
            continue
        make_folder(month)
        move_file(filename, month)


if __name__ == "__main__":
    main()
