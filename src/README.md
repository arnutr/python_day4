# Python Day 4 - Code Examples

ชุดไฟล์ตัวอย่างประกอบการสอน Python Day 4

## โครงสร้างไฟล์

- ไฟล์ `.py` อยู่ที่โฟลเดอร์หลัก
- ไฟล์ข้อมูลตัวอย่างอยู่ใน `data/`
- ไฟล์ผลลัพธ์จาก Mini Project จะสร้างใน `output/`

## รายการไฟล์และ Slide อ้างอิง

| ไฟล์ | Slide | หัวข้อ | คำสั่งรัน |
|---|---:|---|---|
| `01_try_except_basic.py` | 8 | try/except พื้นฐาน: รับราคาสินค้าและจำนวน โดยป้องกัน ValueError | `python 01_try_except_basic.py` |
| `02_read_sales_file_safe.py` | 10 | จับ Exception หลายประเภทจากการอ่านไฟล์และแปลงตัวเลข | `python 02_read_sales_file_safe.py` |
| `03_try_else_score.py` | 12 | else ของ try: ทำงานเมื่อไม่มี Exception | `python 03_try_else_score.py` |
| `04_finally_cleanup_demo.py` | 13 | finally: ส่วนที่ทำงานเสมอ ไม่ว่าจะเกิด Error หรือไม่ | `python 04_finally_cleanup_demo.py` |
| `05_bare_except_antipattern.py` | 14 | Anti-pattern: เปรียบเทียบ bare except กับการระบุ Exception ที่ชัดเจน | `python 05_bare_except_antipattern.py` |
| `06_raise_discount_validation.py` | 15 | raise: สร้าง Exception เมื่อข้อมูลผิดกติกาของงาน | `python 06_raise_discount_validation.py` |
| `07_custom_exception_score.py` | 16 | Custom Exception: สร้างชนิด Error สำหรับงานเฉพาะ | `python 07_custom_exception_score.py` |
| `08_traceback_demo.py` | 18-19 | อ่าน Traceback และวิเคราะห์จุดเกิด Error อย่างเป็นระบบ | `python 08_traceback_demo.py` |
| `09_read_number_loop.py` | 20 | ใช้ Exception ควบคุม Flow อย่างระมัดระวัง: รับตัวเลขจนกว่าจะถูกต้อง | `python 09_read_number_loop.py` |
| `10_lab_score_validation.py` | 21-24 | LAB 1: Raising Exceptions - ตรวจคะแนนให้ถูกต้อง และรับคะแนนจนกว่าจะถูกต้อง | `python 10_lab_score_validation.py` |
| `11_lab_running_sum.py` | 25-28 | LAB 2: Running Sum - รวมตัวเลขอย่างปลอดภัย รับ input ผิดได้ | `python 11_lab_running_sum.py` |
| `12_time_sleep_perf_counter.py` | 31-32 | time module: sleep และ perf_counter สำหรับงานระบบและจับเวลา | `python 12_time_sleep_perf_counter.py` |
| `13_datetime_basics.py` | 33 | datetime basics: date, time, datetime object | `python 13_datetime_basics.py` |
| `14_timestamp_report_name.py` | 34 | สร้าง timestamp สำหรับชื่อรายงานและไฟล์ output | `python 14_timestamp_report_name.py` |
| `15_timedelta_deadline.py` | 35 | timedelta: คำนวณ deadline และระยะเวลาคงเหลือ | `python 15_timedelta_deadline.py` |
| `16_strftime_formats.py` | 36 | strftime(): แปลงวันที่เป็นข้อความหลายรูปแบบ | `python 16_strftime_formats.py` |
| `17_strptime_parse_datetime.py` | 37 | strptime(): แปลงข้อความเป็น datetime ก่อนนำไปคำนวณ | `python 17_strptime_parse_datetime.py` |
| `18_parse_date_with_error.py` | 38-39 | รับมือวันที่ผิดรูปแบบด้วย try/except ValueError | `python 18_parse_date_with_error.py` |
| `19_date_compare_status.py` | 40 | เปรียบเทียบวันที่เพื่อแยกสถานะ overdue / due today / upcoming | `python 19_date_compare_status.py` |
| `20_remaining_days.py` | 41 | คำนวณจำนวนวันคงเหลือหรือเลยกำหนด | `python 20_remaining_days.py` |
| `21_departure_report.py` | 42-46 | LAB 3: Report on Departure Times - คำนวณเที่ยวที่ล่าช้า/ออกก่อน/ตรงเวลา | `python 21_departure_report.py` |
| `22_greet_argv.py` | 51-52 | sys.argv: รับ argument จาก command line แบบง่าย | `python 22_greet_argv.py Arnut` |
| `23_main_guard_demo.py` | 54 | if __name__ == "__main__": แยกโค้ดที่รันตรงกับโค้ดที่ถูก import | `python 23_main_guard_demo.py` |
| `24_tax_argparse.py` | 55-56 | argparse: รับ argument แบบมืออาชีพ พร้อม help message | `python 24_tax_argparse.py 1000 --tax 10` |
| `25_cli_line_counter.py` | 58 และ 61-64 | LAB 4: File Line Counter - รับชื่อไฟล์จาก command line แล้วนับบรรทัด/ตัวอักษร | `python 25_cli_line_counter.py data/sample.txt` |
| `26_logging_light.py` | 60 | Logging Light: แสดงข้อความสถานะให้ผู้ใช้เข้าใจ | `python 26_logging_light.py` |
| `27_personal_report.py` | 66-75 | Final Mini Project: Personal CLI Report Tool - รวม argparse, CSV, datetime, exception handling และ output report | `python 27_personal_report.py data/tasks.csv --output output/today_report.txt` |

## ไฟล์ข้อมูลตัวอย่าง

- `data/sales.txt` ใช้กับ `02_read_sales_file_safe.py`
- `data/sample.txt` ใช้กับ `25_cli_line_counter.py`
- `data/sample_th.txt` ใช้ทดสอบภาษาไทย UTF-8
- `data/tasks.csv` ใช้กับ `27_personal_report.py`

## คำสั่งทดสอบหลัก

```bash
python 01_try_except_basic.py
python 02_read_sales_file_safe.py
python 21_departure_report.py
python 22_greet_argv.py Arnut
python 24_tax_argparse.py 1000 --tax 10
python 25_cli_line_counter.py data/sample.txt
python 27_personal_report.py data/tasks.csv --output output/today_report.txt
```

หมายเหตุ: บางเครื่องอาจต้องใช้ `python3` แทน `python`
