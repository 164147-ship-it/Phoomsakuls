import math

shape = input("เลือกรูปทรง (1=สี่เหลี่ยม, 2=วงกลม): ")

if shape == "1":
    num1 = float(input("กว้าง: "))
    num2 = float(input("สูง: "))
    area = num1 * num2
    per = 2 * (num1 + num2)   # แก้จาก * เป็น +
else:
    r = float(input("รัศมี: "))
    area = math.pi * r ** 2
    per = 2 * math.pi * r

print("พื้นที่คือ ", area)
print("เส้นรอบรูปคือ ", per)
