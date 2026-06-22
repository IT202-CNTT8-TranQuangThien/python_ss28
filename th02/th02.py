from abc import ABC, abstractmethod
import re

class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, title):
        if type(self) is BaseLesson:
            raise TypeError("Không thể khởi tạo trực tiếp đối tượng từ lớp trừu tượng BaseLesson.")
        
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
        
        self.__lesson_code = lesson_code
        self.__title = " ".join(title.strip().upper().split())
        self.__duration_minutes = 0

    @property
    def lesson_code(self):
        return self.__lesson_code

    @property
    def title(self):
        return self.__title

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def _set_duration_minutes(self, minutes):
        if minutes <= 0:
            raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
        self.__duration_minutes = minutes

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    @staticmethod
    def validate_lesson_code(lesson_code):
        return bool(re.match(r"^LMS\d{7}$", lesson_code)) and len(lesson_code) == 10

    @classmethod
    def update_base_points(cls, new_points):
        if new_points <= 0:
            raise ValueError("Điểm cơ sở mới phải lớn hơn 0.")
        cls.base_completion_points = new_points


class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, title):
        super().__init__(lesson_code, title)
        self.video_quality = "1080p"
        self.view_count = 0

    def calculate_completion_score(self):
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data):
        if isinstance(new_data, dict):
            if "video_quality" in new_data:
                self.video_quality = new_data["video_quality"]
            if "duration_minutes" in new_data:
                self._set_duration_minutes(new_data["duration_minutes"])

    def play_video(self):
        self.view_count += 1


class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code, title):
        super().__init__(lesson_code, title)
        self.number_of_testcases = 0
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self):
        return self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data):
        if isinstance(new_data, dict):
            if "number_of_testcases" in new_data:
                val = new_data["number_of_testcases"]
                if val <= 0:
                    raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
                self.number_of_testcases = val
            if "duration_minutes" in new_data:
                self._set_duration_minutes(new_data["duration_minutes"])


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code, title):
        super().__init__(lesson_code, title)
        self.number_of_testcases = 0
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self):
        score_from_video = self.base_completion_points + (self.duration_minutes * 0.5)
        score_from_coding = self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier
        return score_from_video + score_from_coding

    def update_content(self, new_data):
        if isinstance(new_data, dict):
            if "video_quality" in new_data:
                self.video_quality = new_data["video_quality"]
            if "number_of_testcases" in new_data:
                val = new_data["number_of_testcases"]
                if val <= 0:
                    raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
                self.number_of_testcases = val
            if "duration_minutes" in new_data:
                self._set_duration_minutes(new_data["duration_minutes"])


class AWSS3StorageService:
    def upload_lesson(self, lesson):
        print("[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối tới LMS...")
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn.")

class GoogleCloudStorageService:
    def upload_lesson(self, lesson):
        print("[Hệ thống Google Cloud]: Đang kết nối API bảo mật cao tới máy chủ LMS...")
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn.")

def sync_to_cloud(cloud_service, lesson):
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print("Lỗi [Edge Case 4]: Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông.")


def display_menu():
    print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
    print("1. Khởi tạo bài học mới (Chọn loại bài học nội dung)")
    print("2. Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Cập nhật thời lượng & Nội dung bài học (Tính đa hình)")
    print("4. Xem chi tiết điểm thưởng hoàn thành bài học")
    print("5. Kiểm tra gộp thời lượng & So sánh độ dài bài học (Overloading)")
    print("6. Đồng bộ bài giảng lên Nền tảng Đám mây (Duck Typing)")
    print("7. Thoát chương trình")
    print("============================================")

def main():
    lessons = []
    current_lesson = None

    try:
        sample_lesson = VideoLesson("LMS0099999", "KHOI TAO FRAMEWORK")
        sample_lesson._set_duration_minutes(60)
        lessons.append(sample_lesson)
    except Exception:
        pass

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI BÀI HỌC KHỞI TẠO ---")
            print("1. Video Lesson (Bài học Video Lý Thuyết)")
            print("2. Coding Challenge (Bài tập Thực Hành Code)")
            print("3. Hybrid Assessment (Bài Kiểm Tra Tổng Hợp)")
            type_choice = input("Chọn loại bài học (1-3): ").strip()

            lesson_code = input("Nhập mã bài học 10 ký tự: ").strip()
            title = input("Nhập tiêu đề bài học: ").strip()

            try:
                if type_choice == "1":
                    new_lesson = VideoLesson(lesson_code, title)
                    print("Khởi tạo bài học Video thành công!")
                elif type_choice == "2":
                    new_lesson = CodingChallenge(lesson_code, title)
                    print("Khởi tạo bài học Thực Hành Code thành công!")
                elif type_choice == "3":
                    new_lesson = HybridAssessment(lesson_code, title)
                    print("Khởi tạo bài học Hybrid thành công!")
                else:
                    print("Lựa chọn loại bài học sai quy định.")
                    continue

                lessons.append(new_lesson)
                current_lesson = new_lesson
                print(f"Tiêu đề bài học: {current_lesson.title}")

            except (ValueError, TypeError) as e:
                print(f"Lỗi: {e}")

        elif choice == "2":
            if not current_lesson:
                print("Lỗi: Chưa có bài học nào được chọn hoặc khởi tạo trong hệ thống!")
                continue

            print("\n--- THÔNG TIN BÀI HỌC HIỆN TẠI ---")
            print(f"Loại bài học: {type(current_lesson).__name__}")
            print(f"Nền tảng: {current_lesson.platform_name}")
            print(f"Mã bài học: {current_lesson.lesson_code}")
            print(f"Tiêu đề bài học: {current_lesson.title}")
            print(f"Thời lượng bài học: {current_lesson.duration_minutes} phút")

            if isinstance(current_lesson, VideoLesson):
                print(f"Chất lượng video: {current_lesson.video_quality}")
                print(f"Số lượt xem: {current_lesson.view_count} lượt")
            if isinstance(current_lesson, CodingChallenge):
                print(f"Số lượng testcase lập trình: {current_lesson.number_of_testcases} bài")

            print("\n[Kiểm tra MRO - Thứ tự kế thừa kỹ thuật]:")
            mro_list = [cls.__name__ for cls in type(current_lesson).__mro__]
            print(" -> ".join(mro_list))

        elif choice == "3":
            if not current_lesson:
                print("Lỗi: Chưa có bài học nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- CẬP NHẬT NỘI DUNG & THỜI LƯỢNG ---")
            print("1. Giả lập học viên tăng lượt xem video (Chỉ dành cho Video/Hybrid)")
            print("2. Cập nhật thông số bài học (Thời lượng, testcase...)")
            task_choice = input("Chọn tác vụ (1-2): ").strip()

            try:
                if task_choice == "1":
                    if isinstance(current_lesson, VideoLesson):
                        current_lesson.play_video()
                        print("Ghi nhận thành công! Học viên đã xem video bài học.")
                        print(f"Tổng số lượt xem hiện tại: {current_lesson.view_count} lượt.")
                    else:
                        print("Lỗi: Đối tượng hiện tại không hỗ trợ xem video!")
                elif task_choice == "2":
                    update_data = {}
                    
                    minutes_input = input("Nhập thời lượng bài học mới (bỏ qua nếu không đổi): ").strip()
                    if minutes_input:
                        update_data["duration_minutes"] = float(minutes_input)

                    if isinstance(current_lesson, CodingChallenge) or isinstance(current_lesson, HybridAssessment):
                        tc_input = input("Nhập số lượng testcase kiểm thử mới bổ sung (bỏ qua nếu không đổi): ").strip()
                        if tc_input:
                            update_data["number_of_testcases"] = int(tc_input)

                    if isinstance(current_lesson, VideoLesson):
                        vq_input = input("Nhập chất lượng video mới (bỏ qua nếu không đổi): ").strip()
                        if vq_input:
                            update_data["video_quality"] = vq_input

                    current_lesson.update_content(update_data)
                    print("Cập nhật thông số thành công!")
                    if "number_of_testcases" in update_data:
                        print(f"Số lượng testcase hiện tại trên hệ thống: {current_lesson.number_of_testcases} testcases.")
                else:
                    print("Lỗi: Tác vụ không hợp lệ.")
            except ValueError as e:
                print(f"Lỗi [Edge Case 2]: {e}")

        elif choice == "4":
            if not current_lesson:
                print("Lỗi: Chưa có bài học nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- CHI TIẾT ĐIỂM THƯỞNG HOÀN THÀNH ---")
            print(f"Bài học: {current_lesson.title} (Loại: {type(current_lesson).__name__})")
            print(f"Điểm cơ sở hệ thống: {current_lesson.base_completion_points} XP")
            print(f"Thời lượng tích lũy: {current_lesson.duration_minutes} phút")
            
            if isinstance(current_lesson, CodingChallenge) or isinstance(current_lesson, HybridAssessment):
                print(f"Số lượng testcase cấu hình: {current_lesson.number_of_testcases} bài")
            
            score = current_lesson.calculate_completion_score()
            print(f"Tổng điểm kinh nghiệm (XP) nhận được khi hoàn thành: {score} XP")

        elif choice == "5":
            if not current_lesson:
                print("Lỗi: Chưa có bài học nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH THỜI LƯỢNG (OPERATOR OVERLOADING) ---")
            print(f"Bài học hiện tại (A): {current_lesson.title} (Thời lượng: {current_lesson.duration_minutes} phút)")
            
            print("Danh sách bài học đối ứng khả dụng:")
            for idx, les in enumerate(lessons):
                print(f"{idx}. {les.lesson_code} - {les.title} (Thời lượng: {les.duration_minutes} phút)")

            try:
                les_idx = int(input("Chọn số thứ tự bài học đối ứng (B) từ danh sách: "))
                if les_idx < 0 or les_idx >= len(lessons):
                    print("Lỗi: Lựa chọn nằm ngoài danh sách.")
                    continue

                other_lesson = lessons[les_idx]

                is_less = current_lesson < other_lesson
                if is_less:
                    res_comp = "NGẮN HƠN"
                else:
                    res_comp = "KHÔNG NGẮN HƠN (Dài hơn hoặc bằng)"

                total_minutes = current_lesson + other_lesson

                print(f"[Kết quả So sánh (__lt__)]: Thời lượng bài học A {res_comp} thời lượng bài học B.")
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời lượng học tập của cả 2 bài học là: {total_minutes} phút.")

            except (ValueError, TypeError):
                print("Lỗi [Edge Case 3]: Sai kiểu dữ liệu khi thực hiện toán tử Overloading.")

        elif choice == "6":
            if not current_lesson:
                print("Lỗi: Chưa có bài học nào được chọn hoặc khởi tạo!")
                continue

            print("\n--- ĐỒNG BỘ BÀI GIẢNG LÊN NỀN TẢNG ĐÁM MÂY ---")
            print("1. Đồng bộ lên máy chủ AWS S3 Storage")
            print("2. Đồng bộ lên máy chủ Google Cloud Storage")
            print("3. Thử nghiệm lỗi Dịch vụ không hợp lệ (Bẫy Edge Case 4)")
            cloud_choice = input("Chọn dịch vụ lưu trữ (1-3): ").strip()

            if cloud_choice == "1":
                service = AWSS3StorageService()
                sync_to_cloud(service, current_lesson)
            elif cloud_choice == "2":
                service = GoogleCloudStorageService()
                sync_to_cloud(service, current_lesson)
            elif cloud_choice == "3":
                class InvalidStorageService: pass
                service = InvalidStorageService()
                sync_to_cloud(service, current_lesson)
            else:
                print("Lỗi: Lựa chọn không hợp lệ.")

        elif choice == "7":
            print("Cảm ơn bạn đã trải nghiệm hệ thống Quản lý Bài học Rikkei Academy LMS Pro!")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 7.")

if __name__ == "__main__":
    main()