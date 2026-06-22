from abc import ABC, abstractmethod
import re

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, name):
        if type(self) is BaseEmployee:
            raise TypeError("Không thể khởi tạo trực tiếp đối tượng từ lớp trừu tượng BaseEmployee.")
        
        if not self.validate_employee_code(emp_code):
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        
        self.__emp_code = emp_code
        self.__name = " ".join(name.strip().upper().split())
        self.__working_hours = 0.0

    @property
    def emp_code(self):
        return self.__emp_code

    @property
    def name(self):
        return self.__name

    @property
    def working_hours(self):
        return self.__working_hours
    
    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("Số giờ làm việc cộng thêm không được nhỏ hơn hoặc bằng 0.")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return bool(re.match(r"^RKE\d{7}$", emp_code)) and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate <= 0:
            raise ValueError("Mức lương cơ sở mới phải lớn hơn 0.")
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, name):
        super().__init__(emp_code, name)
        self.teaching_slots = 0

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        print(f"[KPI Giảng viên] Đã cập nhật tỷ lệ hoàn thành chương trình: {progress}% KPI.")

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, name, kpi_target=100000000):
        super().__init__(emp_code, name)
        self.revenue_generated = 0.0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, name):
        super().__init__(emp_code, name)
        self.revenue_generated = 0.0
        self.kpi_target = 100000000

    def calculate_salary(self):
        salary_from_hours = self.working_hours * self.base_salary_rate
        bonus_lecturer = self.teaching_slots * 500000
        bonus_admission = self.revenue_generated * 0.05
        return salary_from_hours + bonus_lecturer + bonus_admission

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Business]: Đang xử lý giao dịch API bảo mật cao...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng TCB đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")

def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(" Lỗi [Edge Case 4]: Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")


def display_menu():
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
    print("4. Tổng hợp quỹ lương và ngân sách chi trả")
    print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
    print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
    print("7. Thoát chương trình")
    print("==============================================")

def main():
    employees = []
    current_employee = None

    try:
        sample_emp = Lecturer("RKE0099999", "Nguyen Van An")
        sample_emp._add_working_hours(180)
        employees.append(sample_emp)
    except Exception:
        pass

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            type_choice = input("Chọn loại nhân sự (1-3): ").strip()
            
            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            name = input("Nhập họ và tên: ").strip()

            try:
                if type_choice == "1":
                    new_emp = Lecturer(emp_code, name)
                    print(" Tuyển dụng Giảng viên thành công!")
                elif type_choice == "2":
                    new_emp = AdmissionStaff(emp_code, name)
                    print(" Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif type_choice == "3":
                    new_emp = HybridManager(emp_code, name)
                    print(" Tuyển dụng Quản lý Hybrid thành công!")
                else:
                    print(" Lựa chọn loại nhân sự sai quy định.")
                    continue

                employees.append(new_emp)
                current_employee = new_emp
                print(f"Tên nhân sự: {current_employee.name}")
                
            except (ValueError, TypeError) as e:
                print(f" {e}")

        elif choice == "2":
            if not current_employee:
                print(" Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
                continue
            
            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {type(current_employee).__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            
            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")
                
            print("\n[Kiểm tra MRO - Thứ tự kế thừa kỹ thuật]:")
            mro_list = [cls.__name__ for cls in type(current_employee).__mro__]
            print(" -> ".join(mro_list))

        elif choice == "3":
            if not current_employee:
                print(" Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task_choice = input("Chọn tác vụ (1-2): ").strip()

            try:
                if task_choice == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print(" Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ.")
                    else:
                        print(" Đối tượng hiện tại không có chức năng giảng dạy!")
                elif task_choice == "2":
                    if isinstance(current_employee, HybridManager) or isinstance(current_employee, AdmissionStaff):
                        val = float(input("Nhập giá trị doanh số hợp đồng mới mang về: "))
                        current_employee.update_kpi(val)
                        print("\n✅ Cập nhật KPI thành công!")
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
                    elif isinstance(current_employee, Lecturer):
                        val = float(input("Nhập tỷ lệ phần trạng tiến độ KPI đạt được: "))
                        current_employee.update_kpi(val)
                else:
                    print(" Tác vụ không hợp lệ.")
            except ValueError as e:
                print(f" Lỗi [Edge Case 2]: {e}")

        elif choice == "4":
            if not current_employee:
                print(" Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(f"Nhân sự: {current_employee.name} (Loại: {type(current_employee).__name__})")
            print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
            
            luong_cung = current_employee.working_hours * current_employee.base_salary_rate
            tong_luong = current_employee.calculate_salary()
            phu_cap = tong_luong - luong_cung

            print(f"Lương cứng tính theo giờ: {luong_cung:,.0f} VND")
            print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {phu_cap:,.0f} VND")
            print(f"Tổng lương thực nhận tháng này: {tong_luong:,.0f} VND")

        elif choice == "5":
            if not current_employee:
                print(" Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(f"Nhân sự hiện tại (A): {current_employee.name} (Giờ công: {current_employee.working_hours} giờ)")
            
            print("Danh sách nhân sự đối ứng khả dụng:")
            for idx, emp in enumerate(employees):
                print(f"{idx}. {emp.emp_code} - {emp.name} (Giờ công: {emp.working_hours})")
                
            try:
                emp_idx = int(input("Chọn số thứ tự nhân sự đối ứng (B) từ danh sách: "))
                if emp_idx < 0 or emp_idx >= len(employees):
                    print(" Lựa chọn nằm ngoài danh sách.")
                    continue
                
                other_emp = employees[emp_idx]

                is_less = current_employee < other_emp
                if is_less:
                    res_comp = "ÍT HƠN nhân sự B."
                else:
                    res_comp = "KHÔNG ÍT HƠN (Lớn hơn hoặc bằng) nhân sự B."
                
                total_hours = current_employee + other_emp

                print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {res_comp}")
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")

            except (ValueError, TypeError):
                print(" Lỗi [Edge Case 3]: Sai kiểu dữ liệu khi thực hiện toán tử Overloading.")

        elif choice == "6":
            if not current_employee:
                print(" Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Thử nghiệm lỗi Cổng dịch vụ không hợp lệ (Bẫy Edge Case 4)")
            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()

            amount = current_employee.calculate_salary()

            if bank_choice == "1":
                service = VietcombankCorporateService()
                execute_payroll(service, current_employee, amount)
            elif bank_choice == "2":
                service = TechcombankCorporateService()
                execute_payroll(service, current_employee, amount)
            elif bank_choice == "3":
                class InvalidBankService: pass
                service = InvalidBankService()
                execute_payroll(service, current_employee, amount)
            else:
                print(" Lựa chọn không hợp lệ.")

        elif choice == "7":
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print(" Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 7.")

if __name__ == "__main__":
    main()  