from datetime import date


def main():
    today = date.today()
    deadline = date(2026, 7, 1)
    remaining_days = (deadline - today).days

    if remaining_days < 0:
        print(f"เลยกำหนดแล้ว {-remaining_days} วัน")
    else:
        print(f"เหลืออีก {remaining_days} วัน")


if __name__ == "__main__":
    main()
