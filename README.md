# Gym Management System

A comprehensive gym management system built with Python and Tkinter, using CSV files for data storage.

## Key Features

### 👥 Client Management
- Add new clients through a quick single form
- Automatic client ID generation
- Full client profile including:
  - All personal details
  - Edit client information
  - Freeze / Unfreeze account
  - Soft delete system
- Client table with search and filtering
- View clients with expired memberships
- View clients with outstanding debts

### 🔁 Subscriptions & Renewals
- Create / edit / delete subscription plans
- Renew subscriptions with:
  - Plan selection
  - Payment amount
  - Automatic date calculation
  - Automatic debt updates
- Automatic client status updates
- Payment logging
- Activity tracking

### 💳 Financial System
- Tracking:
  - New subscriptions
  - Renewals
  - Debt payments
- Per client:
  - Full payment history
  - Clear transaction types
- Comprehensive reports:
  - Daily income
  - Monthly income
  - Total revenue
  - Actual revenue
  - Expected revenue (debts)
  - Net income

### 📉 Debt Management
- List of clients with outstanding debts
- Allow partial debt payments
- Prevent negative balances
- Warning cards in dashboard
- Debt reports

### ⏳ Expiry Management
- Automatic client status updates
- Expiry alert system:
  - Uses `expiry_warning_days` setting
  - Highlights clients near expiry
- Dedicated list for expired memberships

### 🕒 Attendance System
- Barcode-based check-in
- Manual ID entry as fallback
- Client status validation before entry
- Stores:
  - Date
  - Time
  - Client ID
- Reports:
  - Daily attendance
  - Monthly attendance
  - Per-client attendance history

### 🏷️ Barcode System
- Automatic barcode generation per client
- Auto-save barcode images
- Regenerate barcodes
- Barcode preview
- System-level barcode printing

### 📊 Dashboard
- Displays:
  - Total clients
  - Expired memberships
  - Clients with debts
  - Revenue summary
- Privacy:
  - All financial values hidden by default
  - Toggle button to show/hide values

### 📑 Reports & Export
- Financial reports
- Debt reports
- Attendance reports
- Expired membership reports
- Export options:
  - CSV (mandatory)
  - PDF (optional - can be added later)

### ⚙️ Settings
- Gym name
- Currency
- Expiry warning days
- Automatic backup settings

### 🧾 Activity Log
- Logs every action:
  - Add client
  - Renewal
  - Payment
  - Attendance
  - Freeze / Unfreeze
- Interface to view logs

### 💾 Backup System
- Automatic backup on startup
- Manual backup button
- Restore backup functionality
- Keeps only last N backups

## Architecture


gym_system/
├── data/ # Data access layer
│ ├── clients.py
│ ├── payments.py
│ ├── attendance.py
│ ├── subscriptions.py
│ ├── settings.py
│ └── activity_log.py
│
├── services/ # Business logic layer
│ ├── client_service.py
│ ├── finance_service.py
│ ├── attendance_service.py
│ ├── barcode_service.py
│ ├── report_service.py
│ └── backup_service.py
│
├── ui/ # User interface layer
│ ├── dashboard.py
│ ├── clients.py
│ ├── client_profile.py
│ ├── add_client.py
│ ├── edit_client.py
│ ├── renewal.py
│ ├── pay_debt.py
│ ├── barcode_viewer.py
│ ├── attendance.py
│ ├── finance.py
│ ├── reports.py
│ ├── settings.py
│ ├── subscriptions.py
│ ├── activity_log.py
│ ├── backup.py
│ └── constants.py
│
├── main.py
├── requirements.txt
└── README.md


## Architectural Rules

1. **UI → Service → Data**: UI never accesses CSV directly
2. All calculations are centralized in service layer
3. No hardcoded values
4. No duplicated logic
5. No UI logic inside data layer
6. Clear error messages for users
7. Backward compatibility for old files

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
Run the application:
python main.py
Required Files
clients.csv - Client data
subscriptions.csv - Subscription plans
payments.csv - Payment history
attendance.csv - Attendance logs
activity_log.csv - Activity logs
settings.csv - System settings

These files are created automatically on first run.

Auto-Generated Folders
barcodes/ - Barcode images folder
backups/ - Backup files folder
Usage
Add Client: From dashboard or clients menu
Attendance Check-in: From attendance menu (manual or barcode)
Renew Subscription: Clients → Renew Subscription
Pay Debt: Clients → Pay Debt
View Reports: Reports section
Backup System: Backup section
Technical Features
Python 3.7+
Tkinter (ttk) UI framework
Pandas for data handling
python-barcode for barcode generation
Pillow for image processing
License

Mohamed Ehab Kassem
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

