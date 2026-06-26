from pathlib import Path


def main():
    filename = Path("data/sales.txt")

    try:
        value = float(filename.read_text(encoding="utf-8").strip())
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ {filename}")
    except ValueError:
        print("ข้อมูลในไฟล์ไม่ใช่ตัวเลข")
    except PermissionError:
        print("ไม่มีสิทธิ์อ่านไฟล์นี้")
    else:
        print(f"ยอดขาย = {value:,.2f}")


if __name__ == "__main__":
    main()
