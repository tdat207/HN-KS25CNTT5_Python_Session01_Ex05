import random

print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
name = input("Tên bệnh nhân: ")
gender = input("Giới tính: ")
birth_year = int(input("Năm sinh: "))
phone = input("Số điện thoại: ")
email = input("Email: ")
symptoms = input("Triệu chứng: ")
fee = float(input("Chi phí khám: "))


random_num = random.randint(100, 999)
patient_id = f"BN{birth_year}{random_num}"

print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã bệnh nhân : {patient_id} - {type(patient_id)}")
print(f"Tên bệnh nhân: {name} - {type(name)}")
print(f"Giới tính : {gender} - {type(gender)}")
print(f"Năm sinh : {birth_year} - {type(birth_year)}")
print(f"SĐT : {phone} - {type(phone)}")
print(f"Email : {email} - {type(email)}")
print(f"Triệu chứng : {symptoms} - {type(symptoms)}")
print(f"Chi phí : {fee} - {type(fee)}")