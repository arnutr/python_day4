def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("กรุณากรอกตัวเลขใหม่อีกครั้ง")


def main():
    price = read_number("ราคาสินค้า: ")
    quantity = read_number("จำนวน: ")
    print(f"ยอดรวม = {price * quantity:.2f}")


if __name__ == "__main__":
    main()
