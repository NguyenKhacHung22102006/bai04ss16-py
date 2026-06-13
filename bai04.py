from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def find_patient_index(records, patient_id):
    for i in range(len(records)):
        if records[i].startswith(patient_id):
            return i
    return -1

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    
    print("--- DANH SÁCH BỆNH NHÂN ----------------------------")
    
    for i, record in enumerate(records, 1):
        parts = record.split("-")
        print(f"{i}. [{parts[0]}] {parts[1]:15} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
    
    print("--------------------------------------------------")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    
    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    
    name = input("Nhập tên bệnh nhân: ").replace("-", " ").title()
    
    current_year = datetime.now().year
    
    while True:
        year = input("Nhập năm sinh: ")
        if not year.isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        
        year = int(year)
        if year < 1900 or year > current_year:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        
        break
    
    diagnosis = input("Nhập chẩn đoán: ").replace("-", " ")
    diagnosis = diagnosis.capitalize()
    
    new_record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(new_record)
    
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu đã lưu:", new_record)
def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN ---")
    
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    
    index = find_patient_index(records, patient_id)
    
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return
    
    parts = records[index].split("-")
    
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    new_diag = input("Nhập chẩn đoán mới: ").replace("-", " ")
    new_diag = new_diag.capitalize()
    
    parts[3] = new_diag
    
    records[index] = "-".join(parts)
    
    print("Cập nhật chẩn đoán thành công!")
def generate_age_report(records):
    print("\n--- BÁO CÁO ĐỘ TUỔI ---")
    
    child = adult = elderly = 0
    current_year = datetime.now().year
    
    for record in records:
        year = int(record.split("-")[2])
        age = current_year - year
        
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1
    
    print(f"Trẻ em: {child}")
    print(f"Trưởng thành: {adult}")
    print(f"Người cao tuổi: {elderly}")
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN =====")
        print("1. Xem danh sách")
        print("2. Thêm bệnh nhân")
        print("3. Cập nhật chẩn đoán")
        print("4. Báo cáo độ tuổi")
        print("5. Thoát")
        
        choice = input("Chọn: ")
        
        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ!")
main()