import sys


def main():
    print(sys.argv)

    if len(sys.argv) < 2:
        print("วิธีใช้: python 22_greet_argv.py <name>")
        sys.exit(1)

    name = sys.argv[1]
    print(f"สวัสดี {name}")


if __name__ == "__main__":
    main()
