def calculate_discount(price, percent):
    if price < 0:
        raise ValueError("price ต้องไม่ติดลบ")
    if not 0 <= percent <= 100:
        raise ValueError("percent ต้องอยู่ระหว่าง 0-100")
    return price * percent / 100


def main():
    try:
        discount = calculate_discount(1000, 120)
        print(f"ส่วนลด = {discount:.2f}")
    except ValueError as error:
        print(f"ข้อมูลไม่ถูกต้อง: {error}")


if __name__ == "__main__":
    main()
