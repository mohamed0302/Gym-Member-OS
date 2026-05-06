🏋️ Gym Management System

A comprehensive gym management system built with Python and Tkinter, using CSV files for data storage.

🚀 Features
👥 Customer Management
Add new customers through a quick form
Automatic customer ID generation
Full customer profile including:
All personal details
Edit customer information
Freeze / Unfreeze accounts
Soft delete system
Customer table with search and filters
View expired memberships
View customers with debts
🔁 Subscriptions & Renewals
Create / edit / delete subscription plans
Renew subscriptions with:
Plan selection
Payment tracking
Automatic date calculation
Automatic debt update
Auto update customer status
Payment tracking system
Activity logging
💳 Financial System
Tracks:
New subscriptions
Renewals
Debt payments
Each customer has:
Full payment history
Transaction types
Full financial reports:
Daily income
Monthly income
Total income
Actual income
Expected income (debts)
Net profit
📉 Debt Management
List customers with debts
Partial debt payments supported
Prevent negative balances
Dashboard alerts for debts
Debt reports
⏳ Expiry Management
Automatic customer status updates
Expiry warning system using configurable expiry_warning_days
Highlight customers close to expiration
Dedicated expired customers list
🕒 Attendance System
Barcode-based check-in
Manual customer ID input alternative
Validate customer status before entry
Stores:
Date
Time
Customer ID
Reports:
Daily attendance
Monthly attendance
Customer attendance history
🏷️ Barcode System
Automatic barcode generation for each customer
Save barcode images locally
Regenerate barcodes
Preview barcodes
System-level printing support
📊 Dashboard
Displays:
Total customers
Expired memberships
Customers with debts
Revenue summary
Privacy feature:
Financial data hidden by default
Toggle button to show/hide values
📑 Reports & Export
Financial reports
Debt reports
Attendance reports
Expired memberships reports
Export options:
CSV (required)
PDF (optional, can be added later)
⚙️ Settings
Gym name
Currency settings
Expiry warning days
Automatic backup settings
🧾 Activity Log
Tracks all system actions:
Add customer
Renewal
Payment
Attendance
Freeze / Unfreeze actions
Dedicated log viewer
💾 Backup System
Automatic backup on startup
Manual backup option
Restore backups
Keeps only latest N backups
🏗️ Architecture
gym_system/
├── data/            # Data layer (CSV handling)
├── services/        # Business logic layer
├── ui/              # Tkinter UI layer
├── main.py          # Entry point
├── requirements.txt # Dependencies
└── README.md
📌 Architecture Rules
UI → Service → Data separation
All calculations in service layer
No hardcoded values
No duplicated logic
Clear error handling
Backward compatibility support
⚙️ Installation
1. Install dependencies
pip install -r requirements.txt
2. Run the application
python main.py
📂 Required Files
clients.csv
subscriptions.csv
payments.csv
attendance.csv
activity_log.csv
settings.csv

These files are created automatically on first run.

📁 Auto Generated Folders
barcodes/ → barcode images
backups/ → system backups
🧭 Usage
Add new customer from dashboard
Register attendance (barcode or manual ID)
Renew subscriptions from customer list
Pay debts from customer profile
View reports section
Manage backups
🛠️ Tech Stack
Python 3.7+
Tkinter (ttk)
Pandas
python-barcode
Pillow
📄 License

Developed by Mohamed Ehab Qassem
-----------------------------------------------------------------------------------
# نظام إدارة الجيم - Gym Management System

نظام إدارة شامل لصالات الجيم مبني بـ Python و Tkinter مع تخزين البيانات في ملفات CSV.

## المميزات الرئيسية

### 👥 إدارة العملاء
- إضافة عميل جديد في نموذج سريع واحد
- توليد تلقائي لرقم العميل
- ملف شخصي كامل لكل عميل يتضمن:
  - جميع التفاصيل
  - تعديل بيانات العميل
  - تجميد/إلغاء تجميد
  - حذف ناعم (soft delete)
- جدول عملاء مع بحث وفلترة
- عرض العملاء المنتهية اشتراكاتهم
- عرض العملاء ذوي المديونيات

### 🔁 الاشتراكات والتجديدات
- إنشاء/تعديل/حذف خطط الاشتراكات
- تجديد اشتراك مع:
  - اختيار الخطة
  - المبلغ المدفوع
  - حساب تلقائي للتواريخ
  - تحديث تلقائي للمديونية
- تحديث تلقائي لحالة العميل
- تسجيل المدفوعات
- تسجيل النشاطات

### 💳 النظام المالي
- تتبع:
  - الاشتراكات الجديدة
  - التجديدات
  - سداد المديونيات
- لكل عميل:
  - سجل كامل للمدفوعات
  - أنواع المعاملات الواضحة
- حسابات شاملة:
  - الإيراد اليومي
  - الإيراد الشهري
  - الإيراد الإجمالي
  - الإيراد الفعلي
  - الإيراد المتوقع (الديون)
  - صافي الدخل

### 📉 إدارة المديونيات
- عرض قائمة العملاء ذوي المديونيات
- السماح بسداد جزئي للمديونية
- منع المديونية السالبة
- بطاقات تحذيرية في لوحة التحكم
- تقارير المديونيات

### ⏳ إدارة الانتهاء
- تحديث تلقائي لحالة العميل
- نظام تنبيهات الانتهاء:
  - استخدام إعدادات `expiry_warning_days`
  - تمييز العملاء القريبين من الانتهاء
- قائمة مخصصة للعملاء المنتهية اشتراكاتهم

### 🕒 نظام الحضور
- تسجيل حضور بالباركود
- إدخال يدوي للرقم كبديل
- التحقق من حالة العميل قبل السماح بالدخول
- تخزين:
  - التاريخ
  - الوقت
  - رقم العميل
- تقارير:
  - الحضور اليومي
  - الحضور الشهري
  - سجل حضور العميل

### 🏷️ نظام الباركود
- توليد باركود لكل عميل
- حفظ صورة الباركود تلقائياً
- إعادة توليد الباركود
- معاينة الباركود
- طباعة الباركود (طباعة على مستوى النظام)

### 📊 لوحة التحكم
- عرض:
  - إجمالي العملاء
  - الاشتراكات المنتهية
  - العملاء ذوي المديونيات
  - ملخص الإيرادات
- الخصوصية:
  - جميع الأرقام المالية مخفية افتراضياً
  - زر تبديل لإظهار/إخفاء الأرقام

### 📑 التقارير والتصدير
- تقارير مالية
- تقارير المديونيات
- تقارير الحضور
- تقارير الاشتراكات المنتهية
- تصدير:
  - CSV (إلزامي)
  - PDF (اختياري - يمكن إضافته لاحقاً)

### ⚙️ الإعدادات
- اسم الجيم
- العملة
- أيام تنبيه الانتهاء
- إعدادات النسخ الاحتياطي التلقائي

### 🧾 سجل النشاطات
- تسجيل كل إجراء:
  - إضافة عميل
  - تجديد
  - دفعة
  - حضور
  - تجميد/إلغاء تجميد
- واجهة لعرض السجلات

### 💾 نظام النسخ الاحتياطي
- نسخ احتياطي تلقائي عند بدء التشغيل
- زر نسخ احتياطي يدوي
- وظيفة استعادة النسخة الاحتياطية
- الاحتفاظ بآخر N نسخ فقط

## البنية المعمارية

```
gym_system/
├── data/                    # طبقة الوصول للبيانات
│   ├── clients.py           # عمليات CSV للعملاء
│   ├── payments.py          # عمليات CSV للمدفوعات
│   ├── attendance.py         # عمليات CSV للحضور
│   ├── subscriptions.py     # عمليات CSV لخطط الاشتراكات
│   ├── settings.py          # عمليات CSV للإعدادات
│   └── activity_log.py      # عمليات CSV لسجل النشاطات
│
├── services/                 # طبقة منطق الأعمال
│   ├── client_service.py    # منطق إدارة العملاء
│   ├── finance_service.py   # منطق المالية
│   ├── attendance_service.py # منطق الحضور
│   ├── barcode_service.py   # منطق الباركود
│   ├── report_service.py    # منطق التقارير
│   └── backup_service.py    # منطق النسخ الاحتياطي
│
├── ui/                       # طبقة واجهة المستخدم
│   ├── dashboard.py         # لوحة التحكم
│   ├── clients.py           # إدارة العملاء
│   ├── client_profile.py    # الملف الشخصي للعميل
│   ├── add_client.py        # إضافة عميل جديد
│   ├── edit_client.py       # تعديل عميل
│   ├── renewal.py           # تجديد اشتراك
│   ├── pay_debt.py          # سداد مديونية
│   ├── barcode_viewer.py    # معاينة الباركود
│   ├── attendance.py        # تسجيل الحضور
│   ├── finance.py           # النظام المالي
│   ├── reports.py           # التقارير
│   ├── settings.py          # الإعدادات
│   ├── subscriptions.py     # إدارة الاشتراكات
│   ├── activity_log.py      # سجل النشاطات
│   ├── backup.py            # النسخ الاحتياطي
│   └── constants.py         # ثوابت الواجهة
│
├── main.py                   # نقطة الدخول الرئيسية
├── requirements.txt          # المتطلبات
└── README.md                 # هذا الملف
```

## القواعد المعمارية

1. **UI → Service → Data**: الواجهة لا تتعامل مباشرة مع CSV
2. جميع الحسابات مركزية في طبقة الخدمات
3. لا توجد قيم ثابتة (hardcoded)
4. لا يوجد منطق مكرر
5. لا يوجد منطق UI داخل طبقة البيانات
6. رسائل خطأ واضحة للمستخدمين
7. دعم التراجع (backward compatibility) للملفات القديمة

## التثبيت

1. تثبيت المتطلبات:
```bash
pip install -r requirements.txt
```

2. تشغيل التطبيق:
```bash
python main.py
```

## الملفات المطلوبة

- `clients.csv` - بيانات العملاء
- `subscriptions.csv` - خطط الاشتراكات
- `payments.csv` - سجل المدفوعات
- `attendance.csv` - سجل الحضور
- `activity_log.csv` - سجل النشاطات
- `settings.csv` - الإعدادات

يتم إنشاء هذه الملفات تلقائياً عند أول تشغيل.

## الملفات والمجلدات التلقائية

- `barcodes/` - مجلد صور الباركود
- `backups/` - مجلد النسخ الاحتياطية

## الاستخدام

1. **إضافة عميل جديد**: من لوحة التحكم أو قائمة العملاء
2. **تسجيل الحضور**: من قائمة الحضور (يدوياً أو بالباركود)
3. **تجديد اشتراك**: من قائمة العملاء → تجديد اشتراك
4. **سداد مديونية**: من قائمة العملاء → سداد مديونية
5. **عرض التقارير**: من قائمة التقارير
6. **النسخ الاحتياطي**: من قائمة النسخ الاحتياطي

## الميزات التقنية

- **Python 3.7+**
- **Tkinter (ttk)** للواجهة
- **Pandas** لمعالجة البيانات
- **python-barcode** لتوليد الباركود
- **Pillow** لمعالجة الصور

## الترخيص

محمد ايهاب قاسم
----------------------------------------------------

