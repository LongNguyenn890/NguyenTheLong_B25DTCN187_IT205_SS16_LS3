patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):

    if patient_list == []:
        print('Hiện không có bệnh nhân nào đang điều trị. ')
        return
    print('----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----')

    for index, patient in enumerate(patient_list):

        print(f'{index + 1}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}')


def validate_gender(gender_input):

    if gender_input == 'nam' or gender_input == 'nu':
        return True
    return False

def add_patient(patient_list):

    patient_id = input('Nhập mã bệnh nhân: ').strip().upper()

    if not patient_id:
        print('Mã bệnh nhân không được để trống!')
        return
    
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            found = True
            break

    if found:
        print('Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!')
        return
    else:

        patient_name = input("Nhập tên bệnh nhân: ").strip().title()

        if not patient_name:
            print('Tên bệnh nhân không được để trống !')
            return

        gender = input('Nhập giới tính Nam/Nu: ').strip().lower()

        checked = validate_gender(gender)

        if not checked:
            print('Giới tính không hợp lệ, vui lòng nhập lại!')
            return
        else: 

            symptom = input('Nhập chuẩn đoán bệnh: ').strip().capitalize()

            new_patient = [patient_id, patient_name, gender.title(), symptom]

            patients.append(new_patient)

            print('Tiếp nhận bệnh nhân thành công!')

def  find_patient_index(patient_list, patient_id):

    for index, patient in enumerate(patient_list):

        if patient_id == patient[0]:
            return index
        
    return -1

def update_diagnosis(patient_list):

    patient_id = input('Nhập mãn bệnh nhân cần cập nhật: ').strip().upper()

    find_index = find_patient_index(patient_list,patient_id)

    if find_index == -1:
        print("Không tìm thấy mã bệnh nhân !")
        return
    
    if not patient_id:
        print('Mã bệnh nhân không được để trống !')
        return
    print(f'Tìm thấy bệnh nhân: {patient_list[find_index][1]}')
    print(f'Chuẩn đoán hiện tại: {patient_list[find_index][3]}')

    new_symptom = input('Nhập chuẩn đoná mới: ').capitalize()

    if not new_symptom:
        print('Chẩn đoán bệnh không được để trống!')
        return

    patient_list[find_index][3] = new_symptom

    print('Cập nhật chẩn đoán bệnh thành công!')

def search_by_disease(patient_list):
    disease_name = input('Nhập từ khóa tên bệnh: ').lower().strip()
    count = 0
    for index, patient in enumerate(patient_list):
        if disease_name in patient[3].lower():
            count += 1
            print(f'{index + 1}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}')

    if count == 0:
        print('Không tìm thấy bệnh nhân nào phù hợp.')

    print(f'Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến {disease_name}')
    
if __name__ == '__main__':

    while True:

        print('''
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
Hiển thị danh sách bệnh nhân
Tiếp nhận bệnh nhân mới
Cập nhật chẩn đoán bệnh theo mã BN
Tìm kiếm và thống kê theo tên bệnh
Thoát chương trình
===========================================
''')
        
        choice = int(input('Nhập lựa chọn của bạn: '))

        match choice:
            case 1:
                display_patients(patients)

            case 2:
                add_patient(patients)

            case 3:
                update_diagnosis(patients)

            case 4:
                search_by_disease(patients)

            case 5:
                break
                