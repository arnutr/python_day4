def demo_not_recommended():
    # ตัวอย่างเพื่อการสอนเท่านั้น: ไม่ควรใช้ bare except ในงานจริง
    try:
        value = 0
        result = 10 / value
        print(result)
    except:
        print("เกิดข้อผิดพลาด แต่ไม่รู้ชัดว่าเกิดจากอะไร")


def demo_recommended():
    try:
        value = 0
        result = 10 / value
        print(result)
    except ZeroDivisionError:
        print("ตัวหารต้องไม่เป็นศูนย์")
    except NameError:
        print("ยังไม่ได้ประกาศตัวแปร value")


def main():
    print("=== ตัวอย่างที่ไม่แนะนำ ===")
    demo_not_recommended()
    print("\n=== ตัวอย่างที่แนะนำกว่า ===")
    demo_recommended()


if __name__ == "__main__":
    main()
