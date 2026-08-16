# ============================================
# برنامه جمع دو عدد - سه روش مختلف
# ============================================

# روش اول: دریافت اعداد از کاربر (تعاملی)
print("=== روش اول: ورودی از کاربر ===")
num1 = float(input("عدد اول را وارد کنید: "))
num2 = float(input("عدد دوم را وارد کنید: "))
result1 = num1 + num2
print(f"نتیجه جمع: {result1}\n")


# روش دوم: استفاده از تابع
print("=== روش دوم: استفاده از تابع ===")
def sum_numbers(a, b):
    return a + b

x = 5
y = 7
result2 = sum_numbers(x, y)
print(f"جمع {x} و {y} برابر است با: {result2}\n")


# روش سوم: جمع اعداد ثابت
print("=== روش سوم: اعداد ثابت ===")
num1_fixed = 10
num2_fixed = 20
result3 = num1_fixed + num2_fixed
print(f"جمع {num1_fixed} و {num2_fixed} برابر است با: {result3}\n")


# روش چهارم (اضافی): جمع چند عدد با حلقه
print("=== روش چهارم: جمع چند عدد با حلقه ===")
numbers = [15, 25, 30, 10]
total = sum(numbers)
print(f"جمع اعداد {numbers} برابر است با: {total}")