import cv2
import numpy as np
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

# تابع کمکی برای اصلاح رندر متن فارسی
def fix_persian(text):
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)

# ۱. ساخت بوم‌های خالی (سیاه) با ابعاد 300x300
img1 = np.zeros((300, 300), dtype="uint8")
img2 = np.zeros((300, 300), dtype="uint8")

# ۲. رسم اشکال هندسی (رنگ سفید = 255)
cv2.rectangle(img1, (50, 50), (250, 250), 255, -1)
cv2.circle(img2, (150, 150), 120, 255, -1)

# ۳. اعمال عملیات Bitwise
bitwise_and = cv2.bitwise_and(img1, img2)
bitwise_or = cv2.bitwise_or(img1, img2)
bitwise_xor = cv2.bitwise_xor(img1, img2)
bitwise_not = cv2.bitwise_not(img1)

# ۴. تنظیم داده‌ها برای نمایش
images = [img1, img2, bitwise_and, bitwise_or, bitwise_xor, bitwise_not]

# لیست شامل (عنوان اصلی، توضیح زیرنویس)
info = [
    ('Rectangle (img1)', 'مستطیل پایه (تصویر اول)'),
    ('Circle (img2)', 'دایره پایه (تصویر دوم)'),
    ('AND', 'اشتراک: فقط نواحی مشترک سفید می‌مانند'),
    ('OR', 'اجتماع: ترکیب تمام نواحی هر دو شکل'),
    ('XOR', 'تفاضل متقارن: فقط نواحی غیرمشترک'),
    ('NOT (img1)', 'متمم: معکوس کردن رنگ‌های مستطیل')
]

plt.figure(figsize=(14, 9))

for i in range(6):
    ax = plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    
    # تنظیم عنوان بالای شکل
    plt.title(info[i][0], fontsize=14, fontweight='bold', pad=10)
    
    # غیرفعال کردن محورها
    plt.axis('off')
    
    # اصلاح متن فارسی با تابع کمکی
    persian_text = fix_persian(info[i][1])
    
    # اضافه کردن زیرنویس در پایین شکل
    plt.text(150, 340, persian_text, 
             fontsize=12, color='darkred', 
             horizontalalignment='center',
             verticalalignment='top')

plt.tight_layout(pad=3.0)
plt.show()
