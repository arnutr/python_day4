RUN_ERROR_DEMO = False


def divide(a, b):
    return a / b


def main():
    x = 10
    y = 0
    print(divide(x, y))


if __name__ == "__main__":
    if RUN_ERROR_DEMO:
        main()
    else:
        print("ไฟล์นี้ใช้สอนการอ่าน Traceback")
        print("ถ้าต้องการให้เกิด Error จริง ให้เปลี่ยน RUN_ERROR_DEMO = True")
