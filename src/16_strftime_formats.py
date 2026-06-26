from datetime import datetime


def main():
    now = datetime.now()

    print(now.strftime("%Y-%m-%d"))
    print(now.strftime("%d/%m/%Y"))
    print(now.strftime("%H:%M:%S"))
    print(now.strftime("%Y-%m-%d %H:%M"))


if __name__ == "__main__":
    main()
