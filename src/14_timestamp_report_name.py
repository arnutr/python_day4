from datetime import datetime


def main():
    now = datetime.now()
    report_name = now.strftime("report_%Y%m%d_%H%M%S.txt")

    print(f"สร้างรายงานเมื่อ: {now}")
    print(f"ชื่อไฟล์รายงาน: {report_name}")


if __name__ == "__main__":
    main()
