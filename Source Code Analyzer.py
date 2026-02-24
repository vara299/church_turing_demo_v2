def analyze_code(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    func = cls = comments = 0

    for line in lines:
        line = line.strip()
        if line.startswith("def "):
            func += 1
        elif line.startswith("class "):
            cls += 1
        elif line.startswith("#"):
            comments += 1

    print("\n--- Code Analysis Report ---")
    print("Functions:", func)
    print("Classes:", cls)
    print("Comments:", comments)


# Main Program
file = input("Enter source code filename: ")
analyze_code(file)
