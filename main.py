import os
from time import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Không tìm thấy GEMINI_API_KEY. Kiểm tra lại file .env")

client = genai.Client(api_key=api_key)

HUONG_DAN = (
    "Bạn là trợ lý cá nhân của một sinh viên ngành Công nghệ thông tin. "
    "Mặc định trả lời bằng tiếng Việt, ngắn gọn, dễ hiểu, có ví dụ. "
    "Nếu mình hỏi bằng tiếng Anh hoặc tiếng Trung thì trả lời bằng ngôn ngữ đó. "
    "Nếu không chắc chắn, hãy nói rõ là không chắc, đừng bịa."
)

chat = client.chats.create(
       model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(system_instruction=HUONG_DAN),
)

print("AI cá nhân đã sẵn sàng. Gõ 'thoat' để thoát.\n")

while True:
    cau_hoi = input("Bạn: ").strip()
    if cau_hoi.lower() == "thoat":
        print("Tạm biệt!")
        break
    if not cau_hoi:
        continue
    for lan_thu in range(3):
        try:
            tra_loi = chat.send_message(cau_hoi)
            print("AI:", tra_loi.text, "\n")
            break
        except Exception as e:
            if "503" in str(e) and lan_thu < 2:
                print("Server đang bận, thử lại sau 5 giây...")
                time.sleep(5)
            else:
                print("Có lỗi:", e, "\n")
                break