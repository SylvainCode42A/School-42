import sys


if __name__ == "__main__":
    print("=== Command Quest ===\n")
    if len(sys.argv) == 1:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
        total_args = len(sys.argv)
    else:
        print(f"Program name: {sys.argv[0]}")
        nbrs_args = len(sys.argv) - 1
        print(f"Arguments received: {nbrs_args}")
        i = 1
        while i < len(sys.argv):
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
        total_args = len(sys.argv)
    print(f"Total arguments: {total_args}")
