# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

# --------------------------
# رفع مشکل جدا شدن حروف فارسی
# --------------------------
# برای نمایش صحیح فارسی، از arabic_reshaper و python-bidi استفاده می‌کنیم (اگر نصب باشند).
# نصب در پایتون:
# pip install arabic-reshaper python-bidi
try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def fa(text):
        if text is None:
            return ""
        # اعمال شکل‌دهی و دوجهته برای فارسی
        return get_display(arabic_reshaper.reshape(text))
except Exception:
    # اگر کتابخانه‌ها نصب نباشند، متن را همان‌طور نشان می‌دهیم (ممکن است حروف جدا شوند).
    def fa(text):
        return text

# --------------------------
# تنظیم فونت فارسی
# --------------------------
def set_persian_font():
    # مسیرهای رایج فونت‌ها؛ در صورت نیاز مسیر شخصی را جایگزین کنید.
    candidate_paths = [
        "C:/Windows/Fonts/Vazir.ttf",
        "C:/Windows/Fonts/Vazirmatn-Regular.ttf",
        "C:/Windows/Fonts/IRNazanin.ttf",
        "C:/Windows/Fonts/BNazanin.ttf",
        "C:/Windows/Fonts/Tahoma.ttf",
        "/usr/share/fonts/truetype/vazir/Vazir.ttf",
        "/usr/share/fonts/truetype/vazirmatn/Vazirmatn-Regular.ttf",
        "/Library/Fonts/Vazirmatn-Regular.ttf",
        "/Library/Fonts/Tahoma.ttf"
    ]
    font_path = None
    for p in candidate_paths:
        if os.path.exists(p):
            font_path = p
            break
    if font_path:
        prop = fm.FontProperties(fname=font_path)
        plt.rcParams['font.family'] = prop.get_name()
    else:
        # اگر پیدا نشد، حداقل یک فونت عمومی تنظیم می‌کنیم
        plt.rcParams['font.family'] = 'DejaVu Sans'
    # اطمینان از پشتیبانی علائم ریاضی و اعداد
    plt.rcParams['mathtext.fontset'] = 'dejavusans'
    # اندازه پیش‌فرض متن‌ها
    plt.rcParams['font.size'] = 12

set_persian_font()

# --------------------------
# تابع و داده‌های تابع لجستیک
# --------------------------
def logistic_map(r, x):
    return r * x * (1 - x)

r_values = np.linspace(2.5, 4.0, 1000)
iterations = 1000
last = 120  # کمی بیشتر برای خوانایی
results = np.empty((len(r_values), last))

for i, r in enumerate(r_values):
    x = 0.5
    for j in range(iterations):
        x = logistic_map(r, x)
        if j >= (iterations - last):
            results[i, j - (iterations - last)] = x

fixed_points_x = (r_values - 1) / r_values

# --------------------------
# محتوای صفحات
# --------------------------
equations = [
    r'$x_{n+1} = r \cdot x_n \cdot (1 - x_n)$',
    r'$x^* = \frac{r-1}{r}$',
    r'$f^\prime(x) = r(1 - 2x)$',
    r'$A = \pi r^2$',
    r'$F = ma$',
    r'$a^2 + b^2 = c^2$',
    r'$PV = nRT$',
    r'$\int_a^b f(x)\,dx = F(b) - F(a)$',
    r'$\frac{d}{dx} e^x = e^x$'
]

qa_pairs = [
    (fa("1. در تابع لجستیک با r=3.9 و x0=0.5، مقدار x10 را عددی محاسبه کنید."), fa("≈ 0.627 (محاسبه عددی)")),
    (fa("2. اگر r=3.5 باشد، رفتار پس از 100 تکرار چیست؟"), fa("چرخه تناوبی 4 (پایداری تناوبی)")),
    (fa("3. در تابع لجستیک با r=3.9، آیا سیستم آشوبناک است؟"), fa("بله، چون r > 3.57 و حساسیت بالا به شرایط اولیه دارد.")),
    (fa("4. انرژی جنبشی جسم 2kg با سرعت 10m/s را بیابید."), fa("E = 1/2 m v^2 = 100J")),
    (fa("5. انتگرال ∫0^1 x^2 dx را حساب کنید."), fa("1/3")),
    (fa("6. مثلث قائم‌الزاویه با اضلاع 5 و 12، طول وتر را پیدا کنید."), fa("13")),
    (fa("7. گاز با P=3atm, V=10L, T=400K، تعداد مول‌ها را بیابید."), fa("≈ 0.91 mol")),
    (fa("8. مشتق ln(x) در x=2 چیست؟"), fa("0.5")),
    (fa("9. تابع لجستیک با r=4 و x0=0.2 چه رفتاری دارد؟"), fa("کاملاً آشوبناک و مقادیر در بازه [0,1] پراکنده می‌شوند.")),
    (fa("10. سقوط آزاد از ارتفاع 20m: سرعت برخورد را بیابید."), fa("v ≈ 19.8 m/s"))
]

proofs = [
    fa("1) نقاط ثابت تابع لجستیک:"),
    fa("   فرض کنید x* نقطه ثابت باشد، یعنی x* = r x*(1 - x*)."),
    fa("   حل معادله: x*(r - r x* - 1) = 0 → x* = 0 یا x* = (r - 1)/r."),
    fa("2) پایداری نقطه ثابت:"),
    fa("   مشتق f(x) = r(1 - 2x). نقطه ثابت پایدار است اگر |f'(x*)| < 1."),
    fa("   برای x*=0: |f'(0)| = |r| < 1 → فقط وقتی r < 1 پایدار."),
    fa("   برای x*=(r-1)/r: |r(1 - 2(r-1)/r)| = |2 - r| < 1 → 1 < r < 3."),
    fa("3) پس از r=3 تناوب آغاز می‌شود و با افزایش r به آشوب می‌رسیم (تقسیم دوره‌ها).")
]

research1 = [
    fa("1) نظریه آشوب: مطالعه سیستم‌های غیرخطی با حساسیت شدید به شرایط اولیه."),
    fa("2) اثر پروانه‌ای: تغییر کوچک در ورودی می‌تواند خروجی را به‌طور چشمگیر تغییر دهد."),
    fa("3) مدل‌های ساده مثل تابع لجستیک می‌توانند رفتار بسیار پیچیده تولید کنند."),
    fa("4) گذار از نظم به بی‌نظمی با تغییر پارامتر کنترل (مثلاً r)."),
]

research2 = [
    fa("1) شاخص لیاپانوف (Lyapunov exponent):"),
    fa("   میانگین لگاریتمی کشش‌های موضعی؛ اگر مثبت باشد → آشوب."),
    fa("   برای لجستیک: λ ≈ lim (1/N) Σ ln|f'(x_n)|."),
    fa("2) نمودار شاخه‌ای (Bifurcation):"),
    fa("   نمایش تغییر رفتار پایا با تغییر r: نقطه ثابت → دوشاخه → چهارشاخه → آشوب."),
    fa("3) پنجره‌های تناوب در دل آشوب (مانند دوره 3 و 5).")
]

research3 = [
    fa("1) کاربردها:"),
    fa("   - هواشناسی: مدل لورنز، پیش‌بینی میان‌مدت دشوار."),
    fa("   - زیست‌شناسی: مدل‌های جمعیت، همه‌گیری."),
    fa("   - اقتصاد: نوسانات بازار، حساسیت بالا."),
    fa("   - مهندسی: مدارهای غیرخطی، دینامیک سیالات."),
    fa("2) روش‌های تحلیل: نگاشت‌های بازگشتی، نگاشت فاز، سری زمانی، طیف توان.")
]

# دو صفحه تحقیق بیشتر (درخواست کاربر)
research4 = [
    fa("1) اندازه‌گیری تقریبی شاخص لیاپانوف در عمل:"),
    fa("   - اجرای نگاشت و محاسبه میانگین ln|f'(x_n)| روی مسیر بلند."),
    fa("   - حساس به توزیع مقادیر x و طول مسیر."),
    fa("2) نقش نویز:"),
    fa("   - نویز می‌تواند رفتار ظاهراً تصادفی را تغییر دهد یا پنهان کند."),
    fa("   - تفکیک آشوب ذاتی از نویز خارجی مهم است.")
]

research5 = [
    fa("1) ساختار فرنکتالی در تابع لجستیک:"),
    fa("   - مجموعه نقاط جذب و بازه‌های تناوب دارای ویژگی‌های خودمتشابه‌اند."),
    fa("2) ثابت فایگنباوم:"),
    fa("   - نسبت همگرایی دوشاخه‌ها به عدد ≈ 4.669... نزدیک می‌شود."),
    fa("3) کاربردهای آموزشی:"),
    fa("   - تابع لجستیک نمونه‌ای گویا برای گذار از نظم به آشوب در دوره‌های دانشگاهی.")
]

# --------------------------
# Figure ثابت و ناوبری با کلیدها
# --------------------------
fig = plt.figure(figsize=(15, 10))
current_page = 0  # 0..6

def render_page(page_index):
    fig.clf()
    # رنگ پس‌زمینه هر صفحه برای تزئین
    bg_colors = ['#e3f2fd', '#fff8e1', '#e8f5e9', '#ffebee', '#ede7f6', '#f3e5f5', '#e0f7fa']
    fig.patch.set_facecolor(bg_colors[page_index % len(bg_colors)])

    if page_index == 0:
        # صفحه 1: نمودارها
        gs = fig.add_gridspec(2, 2)
        ax1 = fig.add_subplot(gs[0, 0])
        ax2 = fig.add_subplot(gs[0, 1])
        ax3 = fig.add_subplot(gs[1, :])
        fig.suptitle(fa("تحلیل تابع لجستیک و رفتار آشوبناک"), fontsize=16, color="navy")

        # نمودار لجستیک (مانند نمودار دوشاخه‌ای ساده)
        for k in range(results.shape[1]):
            ax1.plot(r_values, results[:, k], color='black', alpha=0.06)
        ax1.axvline(3.57, color='red', linestyle='--', label=fa("مرز آشوب"))
        ax1.set_xlim(2.5, 4.0)
        ax1.set_ylim(0, 1)
        ax1.set_title(fa("نمودار لجستیک"), color="darkblue")
        ax1.legend(loc="upper left")
        ax1.grid(True, alpha=0.25)

        # نقاط ثابت
        ax2.plot(r_values, fixed_points_x, color='green', label=r'$x^*=(r-1)/r$')
        ax2.axvline(1, color='red', linestyle='--', label=r'$r=1$')
        ax2.set_xlim(2.5, 4.0)
        ax2.set_ylim(-0.1, 1.1)
        ax2.set_title(fa("نقاط ثابت و پایداری"), color="darkgreen")
        ax2.legend(loc="upper left")
        ax2.grid(True, alpha=0.25)

        # رفتار زمانی
        for r in [3.5, 3.8, 3.9]:
            x = 0.5
            x_values = []
            for _ in range(iterations):
                x = logistic_map(r, x)
                x_values.append(x)
            ax3.plot(x_values[-last:], label=f'r={r}')
        ax3.set_title(fa("رفتار زمانی برای rهای مختلف"), color="purple")
        ax3.set_xlabel(fa("تکرار"))
        ax3.set_ylabel("x")
        ax3.legend(loc="upper left")
        ax3.grid(True, alpha=0.25)

        fig.text(0.5, 0.02, fa("کلیدهای راست/چپ یا Space/PageUp/PageDown برای جابه‌جایی صفحات"), ha='center', color='gray')

    elif page_index == 1:
        # صفحه 2: معادلات
        ax = fig.add_subplot(111)
        ax.set_title(fa("معادلات مهم"), fontsize=16, color="darkred")
        ax.axis('off')
        y0, dy = 0.92, 0.08
        for i, eq in enumerate(equations):
            ax.text(0.5, y0 - i*dy, eq, fontsize=18, ha='center', color="navy",
                    bbox=dict(facecolor='lightyellow', edgecolor='black', boxstyle='round,pad=0.5'))
        fig.text(0.5, 0.05, fa("مرور سریع روابط مورد استفاده"), ha='center', color='gray')

    elif page_index == 2:
        # صفحه 3: مثال‌های پیشرفته
        ax = fig.add_subplot(111)
        ax.set_title(fa("10 مثال پیشرفته حل مسئله (آشوب و ریاضی/فیزیک)"), fontsize=16, color="darkblue")
        ax.axis('off')
        y0, dy = 0.94, 0.085  # فاصله بیشتر برای خوانایی
        for i, (q, a) in enumerate(qa_pairs):
            ax.text(0.5, y0 - i*dy, q, fontsize=14, ha='center', color="blue",
                    bbox=dict(facecolor='lavender', edgecolor='black', boxstyle='round,pad=0.5'))
            ax.text(0.5, (y0 - i*dy) - 0.035, fa("جواب: ") + a, fontsize=13, ha='center', color="darkgreen")

    elif page_index == 3:
        # صفحه 4: اثبات‌ها
        ax = fig.add_subplot(111)
        ax.set_title(fa("اثبات معادلات لجستیک و پایداری"), fontsize=16, color="darkred")
        ax.axis('off')
        y0, dy = 0.92, 0.075
        for i, line in enumerate(proofs):
            ax.text(0.08, y0 - i*dy, line, fontsize=14, ha='left', color="black")

    elif page_index == 4:
        # صفحه 5: تحقیق کلی
        ax = fig.add_subplot(111)
        ax.set_title(fa("تحقیق در نظریه آشوب (کلی)"), fontsize=16, color="darkblue")
        ax.axis('off')
        y0, dy = 0.92, 0.085
        for i, line in enumerate(research1):
            ax.text(0.08, y0 - i*dy, line, fontsize=14, ha='left', color="darkgreen")

    elif page_index == 5:
        # صفحه 6: لیاپانوف و شاخه‌ای
        ax = fig.add_subplot(111)
        ax.set_title(fa("شاخص لیاپانوف و نمودار شاخه‌ای (Bifurcation)"), fontsize=16, color="purple")
        ax.axis('off')
        y0, dy = 0.92, 0.085
        for i, line in enumerate(research2):
            ax.text(0.08, y0 - i*dy, line, fontsize=14, ha='left', color="black")

    elif page_index == 6:
        # صفحه 7: کاربردها + صفحات تحقیق اضافه
        ax = fig.add_subplot(111)
        ax.set_title(fa("کاربردها و نکات پیشرفته نظریه آشوب"), fontsize=16, color="teal")
        ax.axis('off')
        y0, dy = 0.92, 0.085
        lines = research3 + [fa("—")] + research4 + [fa("—")] + research5
        for i, line in enumerate(lines):
            ax.text(0.08, y0 - i*dy, line, fontsize=14, ha='left', color="darkblue")

    fig.canvas.draw_idle()

def on_key(event):
    global current_page
    if event.key in ("right", "space", "pagedown"):
        current_page = (current_page + 1) % 7
        render_page(current_page)
    elif event.key in ("left", "backspace", "pageup"):
        current_page = (current_page - 1) % 7
        render_page(current_page)

fig.canvas.mpl_connect("key_press_event", on_key)
render_page(current_page)

# ذخیره تصویر صفحه اول (اختیاری)
output_dir = 'output_directory'
os.makedirs(output_dir, exist_ok=True)
fig.savefig(os.path.join(output_dir, 'page1_initial.png'), dpi=150)

plt.show()




# import numpy as np
# import matplotlib.pyplot as plt
# import os
# # تعریف تابع لجستیک
# def logistic_map(r, x):
#     return r * x * (1 - x)
# # تنظیم پارامترها
# r_values = np.linspace(2.5, 4.0, 1000)  # محدوده مقادیر r
# iterations = 1000  # تعداد کل تکرارها
# last = 100  # تعداد نقاطی که می‌خواهیم ذخیره کنیم
# # لیست‌ها برای ذخیره نتایج
# results = np.empty((len(r_values), last))
# # محاسبه مقادیر لجستیک
# for i, r in enumerate(r_values):
#     x = 0.5  # مقدار اولیه
#     for j in range(iterations):
#         x = logistic_map(r, x)
#         # ذخیره آخرین مقادیر
#         if j >= (iterations - last):
#             results[i, j - (iterations - last)] = x
# # رسم نمودارهای مختلف
# plt.figure(figsize=(15, 10))
# # نمودار 1: رفتار تابع لجستیک
# plt.subplot(2, 2, 1)
# plt.title("نمودار لجستیک")
# plt.xlabel("r")
# plt.ylabel("x")
# plt.plot(r_values, results, color='black', alpha=0.25)
# plt.xlim(2.5, 4)
# plt.ylim(0, 1)
# plt.axvline(3.57, color='red', linestyle='--', label='مرز آشوب')
# plt.legend()
# # نمودار 2: نقاط ثابت
# plt.subplot(2, 2, 2)
# plt.title("نقاط ثابت و پایداری")
# fixed_points_x = (r_values - 1) / r_values  # تعریف نقاط ثابت
# plt.axhline(0, color='black', lw=0.5)
# plt.plot(r_values, fixed_points_x, label='نقطه ثابت 2: $x=(r-1)/r$', color='green')
# plt.axvline(1, color='red', linestyle='--', label='نقطه $r=1$')
# plt.xlabel("r")
# plt.ylabel("نقاط ثابت")
# plt.legend()
# # نمودار 3: رفتار آشوبناک
# plt.subplot(2, 1, 2)
# plt.title("نمودار رفتار آشوبناک")
# for r in [3.5, 3.8, 3.9]:  # مقادیر r برای بررسی رفتار آشوبناک
#     x = 0.5
#     x_values = []
#     for _ in range(iterations):
#         x = logistic_map(r, x)
#         x_values.append(x)
#     plt.plot(x_values[-last:], label=f'r={r}')
# plt.xlabel("تکرار")
# plt.ylabel("x")
# plt.legend()
# # ذخیره نمودارها
# output_dir = 'output_directory'  # نام دایرکتوری مورد نظر
# if not os.path.exists(output_dir):
#     os.makedirs(output_dir)
# # ذخیره نمودار به صورت فایل PNG
# plt.savefig(os.path.join(output_dir, 'chaos_divergence.png'))
# plt.show()
# # صفحه جدید برای نمایش معادلات
# plt.figure(figsize=(10, 12))
# plt.title("معادلات تابع لجستیک")
# plt.axis('off')  # خاموش کردن محورها
# # نمایش معادلات
# equations = [
#     r'$x_{n+1} = r \cdot x_n \cdot (1 - x_n)$',  # تابع لجستیک
#     r'$x^* = \frac{r-1}{r}$',  # نقاط ثابت
#     r'$y = mx + b$',  # معادله خط
#     r'$A = \pi r^2$',  # مساحت دایره
#     r'$E = mc^2$',  # معادله انیشتین
#     r'$F = ma$',  # نیروی دوم نیوتن
#     r'$a^2 + b^2 = c^2$',  # نظریه فیثاغورس
#     r'$PV = nRT$',  # معادله حالت گاز ایده‌آل
#     r'$\int_a^b f(x)dx = F(b) - F(a)$',  # قضیه اساسی حساب دیفرانسیل
#     r'$\frac{d}{dx} e^x = e^x$'  # مشتق تابع نمایی
# ]
# # نمایش معادلات
# for i, equation in enumerate(equations):
#     plt.text(0.5, 0.9 - i * 0.08, equation, fontsize=18, ha='center')
# # نمایش صفحه جدید
# plt.show()
# # صفحه سوم برای نمایش سوال و جواب
# plt.figure(figsize=(10, 12))
# plt.title("10 مثال به صورت سوال و جواب")
# plt.axis('off')  # خاموش کردن محورها
# # لیست سوالات و پاسخ‌ها
# qa_pairs = [
#     ("1. معادله خط چیست؟", "جواب: معادله خط به صورت \(y = mx + b\) بیان می‌شود که در آن \(m\) شیب و \(b\) مقدار تقاطع با محور y است."),
#     ("2. فرمول مساحت دایره چیست؟", "جواب: مساحت دایره به صورت \(A = \pi r^2\) محاسبه می‌شود."),
#     ("3. معادله انیشتین چیست؟", "جواب: معادله انیشتین \(E = mc^2\) انرژی یک جسم را به جرم و سرعت نور مرتبط می‌کند."),
#     ("4. نیروی دوم نیوتن چیست؟", "جواب: نیروی دوم نیوتن بیان می‌کند که \(F = ma\) که در آن \(F\) نیرو، \(m\) جرم و \(a\) شتاب است."),
#     ("5. نظریه فیثاغورس چیست؟", "جواب: نظریه فیثاغورس می‌گوید \(a^2 + b^2 = c^2\) که در آن \(c\) طول وتر مثلث قائم‌الزاویه است."),
#     ("6. معادله حالت گاز ایده‌آل چیست؟", "جواب: معادله حالت گاز ایده‌آل به شکل \(PV = nRT\) است."),
#     ("7. قضیه اساسی حساب دیفرانسیل چیست؟", "جواب: قضیه اساسی حساب دیفرانسیل بیان می‌کند که \(\int_a^b f(x)dx = F(b) - F(a)\) است."),
#     ("8. مشتق تابع نمایی چیست؟", "جواب: مشتق تابع نمایی به صورت \(\frac{d}{dx} e^x = e^x\) است."),
#     ("9. معادله خطی چیست؟", "جواب: معادله خطی معادله‌ای است که می‌تواند به صورت \(Ax + By + C = 0\) نوشته شود."),
#     ("10. فرمول مساحت مثلث چیست؟", "جواب: مساحت مثلث به صورت \(A = \frac{1}{2} \times قاعده \times ارتفاع\) محاسبه می‌شود.")
# ]
# # نمایش سوالات و پاسخ‌ها
# for i, (question, answer) in enumerate(qa_pairs):
#     plt.text(0.5, 0.9 - i * 0.08, question, fontsize=16, ha='center', color='blue')
#     plt.text(0.5, 0.85 - i * 0.08, answer, fontsize=14, ha='center', color='black')
# # نمایش صفحه جدید
# plt.show()



