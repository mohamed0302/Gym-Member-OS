"""
Main Entry Point - Gym Management System
"""
import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog, messagebox
import sys
import os
from data import settings
from services.backup_service import create_backup, ensure_backups_directory
from services.qrcode_service import ensure_qrcodes_directory
from ui.constants import *
from ui.dashboard import DashboardWindow
from ui.clients import ClientsWindow
from ui.attendance import AttendanceWindow
from ui.finance import FinanceWindow
from ui.reports import ReportsWindow
from ui.settings import SettingsWindow
from ui.add_client import AddClientWindow
from ui.subscriptions import SubscriptionsWindow
from ui.activity_log import ActivityLogWindow
from ui.backup import BackupWindow
from ui.qrcodes import QRCodesWindow
from ui.cards import CardsWindow
from ui.alerts import ExpiryAlertsWindow
from ui.attendance_analytics import AttendanceAnalyticsWindow
from ui.qr_checkin_mode import QRCheckInWindow
from ui.login import LoginWindow
from ui.license import LicenseWindow
from ui.expenses import ExpensesWindow
from services import reset_service
from PIL import Image, ImageTk  # Requires Pillow
from ui.styles import StyleManager

# PyInstaller Support: Define BASE_DIR
if getattr(sys, 'frozen', False):
    BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(sys.executable)))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def initialize_database():
    """
    Initialize database files and directories
    """
    import pandas as pd
    
    # Column definitions
    DATA_FILES = {
        "clients.csv": ["client_id", "name", "phone", "subscription_plan", "start_date", 
                       "end_date", "debt", "status", "last_activity_date", "photo_path"],
        "subscriptions.csv": ["name", "days", "price"],
        "payments.csv": ["payment_id", "client_id", "amount", "payment_date", "method", "transaction_type"],
        "attendance.csv": ["attendance_id", "client_id", "client_name", "date", "check_in_time", "method"],
        "activity_log.csv": ["timestamp", "action", "client_id", "details"],
        "settings.csv": ["key", "value"],
        "expenses.csv": ["id", "amount", "category", "date", "note"],
        "expense_categories.csv": ["name"]
    }
    
    files_created = []
    files_updated = []
    
    for filename, columns in DATA_FILES.items():
        file_path = os.path.join(BASE_DIR, filename)
        print("DEBUG PATH:", file_path, type(file_path))
        
        if not os.path.exists(file_path):
            try:
                df = pd.DataFrame(columns=columns)
                df.to_csv(file_path, index=False)
                files_created.append(filename)
                print(f"[LOG] Created new file: {file_path}")
            except Exception as e:
                print(f"[ERROR] Failed to create {filename}: {e}")
        else:
            # Update existing files with missing columns
            # Special handling for expense_categories to ensure defaults
            if filename == "expense_categories.csv":
                try:
                    if pd.read_csv(file_path).empty:
                        pd.DataFrame([{"name": "عمالة"}, {"name": "كهرباء"}, {"name": "صيانة"}]).to_csv(file_path, index=False)
                except: pass
            try:
                # Enforce string type for columns that might be misinterpreted as numeric
                df = pd.read_csv(file_path, dtype={'client_id': str, 'phone': str, 'photo_path': str})
                original_cols = set(df.columns)
                required_cols = set(columns)
                
                missing_cols = required_cols - original_cols
                if missing_cols:
                    for col in missing_cols:
                        df[col] = ""
                    df.to_csv(file_path, index=False)
                    files_updated.append(filename)
                    print(f"[LOG] Updated {filename} with new columns: {', '.join(missing_cols)}")
            except Exception as e:
                print(f"[WARNING] Could not update {filename}: {e}")
    
    # Initialize default settings
    settings.initialize_default_settings()
    
    # Ensure directories exist
    ensure_qrcodes_directory()
    # ensure_backups_directory() # Called via service, but we can ensure path here too
    
    # Ensure photos directory exists
    photos_dir = os.path.join(BASE_DIR, "assets", "clients", "photos")
    os.makedirs(photos_dir, exist_ok=True)
    
    # Ensure membership cards output folder exists
    cards_dir = os.path.join(BASE_DIR, "membership_cards")
    os.makedirs(cards_dir, exist_ok=True)
    
    if files_created:
        print(f"[LOG] Database initialization complete. Created: {', '.join(files_created)}")
    if files_updated:
        print(f"[LOG] Database updated. Files updated: {', '.join(files_updated)}")
    if not files_created and not files_updated:
        print("[LOG] All database files exist and up to date.")

class GymApp:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_layout()
        self.current_view = None
    
    def setup_window(self):
        """Setup main window"""
        gym_name = settings.get_setting("gym_name", "صالة الجيم")
        self.root.title(f"{gym_name} - {APP_TITLE}")
        self.root.geometry(APP_SIZE)
        
        self.apply_theme()

    def apply_theme(self):
        """
        Apply Light/Dark theme dynamically using StyleManager.
        """
        theme_mode = settings.get_setting("theme_mode", "Light")
        self.theme_mode = theme_mode
        StyleManager.apply_styles(theme_mode)

        if theme_mode == "Dark":
            bg = COLOR_BACKGROUND
            status_bg = COLOR_PRIMARY
        else:
            bg = "#F3F4F6"
            status_bg = "#2563EB"
        self.root.configure(bg=bg)
            
        # Update background label color if it exists
        if hasattr(self, 'bg_label') and self.bg_label.winfo_exists():
            self.bg_label.configure(bg=bg)
        
        if hasattr(self, 'canvas') and self.canvas.winfo_exists():
            self.canvas.configure(bg=bg)
        
        if hasattr(self, 'status_bar') and self.status_bar.winfo_exists():
            self.status_bar.configure(style="Status.TLabel", background=status_bg)
    
    def create_layout(self):
        """Create main layout"""
        # Content container
        content_container = ttk.Frame(self.root)
        content_container.pack(expand=True, fill=tk.BOTH)
        
        # Sidebar Container (Fixed width wrapper)
        sidebar_container = ttk.Frame(content_container, width=250, style="Sidebar.TFrame")
        sidebar_container.pack(side=tk.LEFT, fill=tk.Y)
        sidebar_container.pack_propagate(False)
        
        # Sidebar Header (Brand) - Fixed at top (Enhanced styling)
        sidebar_header = ttk.Frame(sidebar_container, style="Sidebar.TFrame", height=90)  # Slightly taller
        sidebar_header.pack(fill=tk.X, pady=(15, 10))  # Better top padding
        
        lbl_brand = ttk.Label(sidebar_header, text="X Zone Gym", 
                             font=("Segoe UI", 18, "bold"),  # Larger font
                             background=COLOR_SIDEBAR_BG, foreground="white")
        lbl_brand.pack(anchor="center", pady=(0, 4))  # Better spacing
        
        lbl_sub = ttk.Label(sidebar_header, text="Management System", 
                           font=("Segoe UI", 10),  # Slightly larger
                           background=COLOR_SIDEBAR_BG, foreground="#9CA3AF")
        lbl_sub.pack(anchor="center")
        
        # Scrollable Sidebar Area
        canvas_frame = ttk.Frame(sidebar_container, style="Sidebar.TFrame")
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        sidebar_canvas = tk.Canvas(canvas_frame, bg=COLOR_SIDEBAR_BG, highlightthickness=0)
        sidebar_scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=sidebar_canvas.yview)
        
        self.sidebar = ttk.Frame(sidebar_canvas, style="Sidebar.TFrame")
        
        # Window in canvas (width slightly less than 250 to fit scrollbar)
        sidebar_canvas.create_window((0, 0), window=self.sidebar, anchor="nw", width=230)
        
        def _configure_sidebar(event):
            sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox("all"))
            
        self.sidebar.bind("<Configure>", _configure_sidebar)
        
        sidebar_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        sidebar_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sidebar_canvas.configure(yscrollcommand=sidebar_scrollbar.set)
        
        # Mousewheel scrolling
        def _on_sidebar_mousewheel(event):
            sidebar_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            
        sidebar_canvas.bind("<MouseWheel>", _on_sidebar_mousewheel)
        self.sidebar.bind("<MouseWheel>", _on_sidebar_mousewheel)
        sidebar_header.bind("<MouseWheel>", _on_sidebar_mousewheel)
        
        # Sidebar buttons
        sidebar_buttons = [
            ("📊 لوحة التحكم", self.show_dashboard),
            ("👥 العملاء", self.open_clients_window),
            ("💳 بطاقات العضوية", self.open_cards_window),
            ("⚠️ التنبيهات", self.open_expiry_alerts_window),
            ("✅ تسجيل الحضور", self.open_check_in_window),
            ("📷 وضع الحضور الذكي", self.open_qr_checkin_mode),
            ("📈 متابعة الحضور", self.open_attendance_analytics),
            ("📱 QR Codes", self.open_qrcodes_window),
            ("💰 المالية", self.open_finance_window),
            ("💸 المصروفات", self.open_expenses_window),
            ("📑 التقارير", self.open_reports_window),
            ("📝 سجل النشاطات", self.open_activity_log),
            ("📦 الاشتراكات", self.open_subscriptions_window),
            ("💾 النسخ الاحتياطي", self.open_backup_window),
            ("⚙️ الإعدادات", self.open_settings_window),
            ("ℹ️ حول النظام", self.open_license_window)
        ]
        
        for text, command in sidebar_buttons:
            btn = ttk.Button(self.sidebar, text=text, command=command, style="Sidebar.TButton", cursor="hand2")
            btn.pack(pady=0, padx=0, fill=tk.X)
            btn.bind("<MouseWheel>", _on_sidebar_mousewheel)
        
        # Main content area
        # Right side wrapper (Header + Content)
        right_wrapper = ttk.Frame(content_container)
        right_wrapper.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        
        # Top Header (Modern Header Bar)
        self.top_header = ttk.Frame(right_wrapper, style="Card.TFrame", height=70)  # Slightly taller
        self.top_header.pack(side=tk.TOP, fill=tk.X, padx=0, pady=0)
        
        gym_name = settings.get_setting("gym_name", "صالة الجيم")
        self.lbl_page_title = ttk.Label(self.top_header, text=gym_name, font=(FONT_FAMILY, 16, "bold"), style="Card.TLabel")  # Larger font
        self.lbl_page_title.pack(side=tk.LEFT, padx=35, pady=20)  # Better padding
        
        # Scrollable content: Ø´Ø±ÙŠØ· ØªÙ…Ø±ÙŠØ± Ø¬Ø§Ù†Ø¨ÙŠ Ø¯Ø§Ø¦Ù…Ø§Ù‹ Ù„Ù„Ù†Ø²ÙˆÙ„ ÙˆØ§Ù„Ø·Ù„ÙˆØ¹
        scroll_container = ttk.Frame(right_wrapper)
        scroll_container.pack(expand=True, fill=tk.BOTH)
        
        initial_bg = COLOR_BACKGROUND if getattr(self, "theme_mode", "Light") == "Dark" else "#F3F4F6"
        self.canvas = tk.Canvas(scroll_container, highlightthickness=0, bg=initial_bg)
        self.scrollbar = ttk.Scrollbar(scroll_container, orient=tk.VERTICAL, command=self.canvas.yview)
        
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.main_frame = ttk.Frame(self.canvas, padding="35")  # Increased padding for more spacious feel
        self.canvas_window = self.canvas.create_window((0, 0), window=self.main_frame, anchor="nw")
        
        def _on_frame_configure(event):
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        
        def _on_canvas_configure(event):
            w = event.width
            self.canvas.itemconfig(self.canvas_window, width=w)
        
        self.main_frame.bind("<Configure>", _on_frame_configure)
        self.canvas.bind("<Configure>", _on_canvas_configure)
        
        # Mouse wheel scroll over main content
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        self.canvas.bind("<MouseWheel>", _on_mousewheel)
        
        # Background Logo Logic
        # Ø¬Ø¹Ù„ Ø§Ù„ØµÙˆØ±Ø© ØªØ§Ø¨Ø¹Ø© Ù„Ù„Ø¥Ø·Ø§Ø± Ø§Ù„Ø«Ø§Ø¨Øª (right_wrapper) ÙˆÙÙŠ Ø§Ù„Ø²Ø§ÙˆÙŠØ© Ø§Ù„Ø³ÙÙ„ÙŠØ© Ø§Ù„ÙŠÙ…Ù†Ù‰
        self.bg_label = tk.Label(right_wrapper, bg=initial_bg)
        self.bg_label.place(relx=0.99, rely=0.99, anchor="se")
        self.update_background_image()
        
        # Status bar (Enhanced styling)
        status_bg = COLOR_PRIMARY if getattr(self, "theme_mode", "Light") == "Dark" else "#2563EB"
        self.status_bar = ttk.Label(self.root, text="النظام جاهز", style="Status.TLabel", 
                                   background=status_bg, foreground="white",
                                   anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Show dashboard by default
        self.show_dashboard()
    
    def update_background_image(self):
        """Load and display background image if set"""
        # Guard against destroyed widget
        try:
            if not hasattr(self, 'bg_label') or not self.bg_label.winfo_exists():
                return
        except tk.TclError:
            return
            
        bg_path = str(settings.get_setting("background_image_path", ""))
        
        print("DEBUG PATH (BG):", bg_path, type(bg_path))
        if bg_path and bg_path != 'nan' and os.path.exists(bg_path):
            try:
                img = Image.open(bg_path)
                # Resize if too big, but keep aspect ratio
                img.thumbnail((150, 150)) 
                # Make it semi-transparent (watermark) requires complex alpha compositing 
                # which is hard in pure Tkinter without modifying the whole frame structure.
                # We will just display it.
                self.bg_photo = ImageTk.PhotoImage(img)
                self.bg_label.config(image=self.bg_photo)
            except Exception as e:
                print(f"Failed to load background: {e}")
        else:
            self.bg_label.config(image="")

    def lift_background(self):
        """Bring background label to front so it's visible over content"""
        if hasattr(self, 'bg_label') and self.bg_label.winfo_exists():
            self.bg_label.lift()

    def show_dashboard(self):
        """Show dashboard"""
        self.clear_main_frame()
        self.current_view = DashboardWindow(self.main_frame, self)
        self.lift_background()
        
        # Check for auto-reset (only once per session ideally, but safe to check here)
        self.root.after(1000, lambda: reset_service.check_auto_reset(self.root))
    
    def open_clients_window(self):
        """Open clients window"""
        self.clear_main_frame()
        self.current_view = ClientsWindow(self.main_frame, self)
        self.lift_background()
    
    def open_cards_window(self):
        """Open membership cards window"""
        self.clear_main_frame()
        self.current_view = CardsWindow(self.main_frame, self)
        self.lift_background()
    
    def open_check_in_window(self):
        """Open check-in window"""
        AttendanceWindow(self.root, self)
    
    def open_qr_checkin_mode(self):
        """Open dedicated QR check-in kiosk mode"""
        QRCheckInWindow(self.root, self)

    def open_attendance_analytics(self):
        """Open attendance analytics"""
        AttendanceAnalyticsWindow(self.root, self)
    
    def open_finance_window(self):
        """Open finance window"""
        if self.check_financial_password():
            FinanceWindow(self.root, self)
    
    def open_expenses_window(self):
        """Open expenses window"""
        if self.check_financial_password():
            self.clear_main_frame()
            self.current_view = ExpensesWindow(self.main_frame, self)
            self.lift_background()

    def open_reports_window(self):
        """Open reports window"""
        ReportsWindow(self.root, self)
    
    def open_settings_window(self):
        """Open settings window"""
        SettingsWindow(self.root, self)
        
    def open_license_window(self):
        LicenseWindow(self.root)
    
    def open_add_client_window(self):
        """Open add client window"""
        AddClientWindow(self.root, self)
    
    def open_subscriptions_window(self):
        """Open subscriptions window"""
        SubscriptionsWindow(self.root, self)
    
    def open_activity_log(self):
        """Open activity log window"""
        ActivityLogWindow(self.root, self)
    
    def open_backup_window(self):
        """Open backup window"""
        BackupWindow(self.root, self)

    def open_qrcodes_window(self):
        """Open QR codes management section"""
        self.clear_main_frame()
        self.current_view = QRCodesWindow(self.main_frame, self)
        self.lift_background()
        
    def open_expiry_alerts_window(self):
        """Open expiry alerts window"""
        ExpiryAlertsWindow(self.root, self)
    
    def clear_main_frame(self):
        """Clear main frame"""
        for widget in self.main_frame.winfo_children():
            # Don't destroy the background label
            if hasattr(self, 'bg_label') and widget == self.bg_label:
                continue
            widget.destroy()
    
    def update_dashboard(self):
        """Update dashboard if visible"""
        if isinstance(self.current_view, DashboardWindow):
            self.current_view.update_data()
    
    def refresh_all(self):
        """Refresh all views"""
        if isinstance(self.current_view, ClientsWindow):
            self.current_view.load_clients_list()
        self.update_dashboard()
        
    def check_financial_password(self):
        """Prompt for financial password"""
        password = simpledialog.askstring("كلمة مرور", "أدخل كلمة المرور المالية:", show="*", parent=self.root)
        if not password:
            return False
        
        correct_pass = settings.get_setting("financial_password", "1234")
        if password == correct_pass:
            return True
        else:
            messagebox.showerror("خطأ", "كلمة المرور غير صحيحة")
            return False

    def apply_settings(self):
        """Apply settings dynamically (title/theme)."""
        gym_name = settings.get_setting("gym_name", "صالة الجيم")
        if hasattr(self, 'lbl_page_title'):
            self.lbl_page_title.config(text=gym_name)
        self.update_background_image()
        self.apply_theme()
        self.lift_background()
    
    def create_backup(self):
        """Create backup"""
        success, backup_path, error = create_backup("manual")
        if success:
            from tkinter import messagebox
            messagebox.showinfo("نجاح", f"تم إنشاء نسخة احتياطية بنجاح في:\n{backup_path}")
        else:
            from tkinter import messagebox
            messagebox.showerror("خطأ", error)

def main():
    """Main entry point"""
    # Initialize database
    initialize_database()
    
    # Create auto-backup on startup (if enabled)
    if settings.get_setting("auto_backup_enabled", "1") == "1":
        create_backup("auto")
    
    # Create and run application
    root = tk.Tk()
    
    def start_app():
        app = GymApp(root)
    
    # Start with Login
    LoginWindow(root, start_app)
    
    # Create backup on close
    def on_closing():
        if settings.get_setting("auto_backup_enabled", "1") == "1":
            create_backup("auto")
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
