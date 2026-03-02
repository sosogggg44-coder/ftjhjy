import subprocess
import time
import os
import sys

# ── إعدادات ──────────────────────────────────────────────────────
SCRIPT_NAME   = "save_chat.py"
CHECK_INTERVAL = 5   # ثوانٍ
LOCK_FILE      = "sync.lock"

def is_running():
    """التحقق مما إذا كان السكريبت يعمل عبر ملف القفل."""
    if os.path.exists(LOCK_FILE):
        try:
            if time.time() - os.path.getmtime(LOCK_FILE) < 60:
                return True
        except:
            pass
    return False

def start_script():
    """تشغيل السكريبت في عملية منفصلة."""
    print(f"🛡️  [GUARD] جاري تشغيل {SCRIPT_NAME}...")
    return subprocess.Popen([sys.executable, SCRIPT_NAME])

def main():
    print("🏰 [FORTRESS GUARD] الحارس نشط | يراقب كل 5 ثوانٍ")

    process = None
    if not is_running():
        process = start_script()
    else:
        print("✅ السكريبت يعمل بالفعل. الحارس في وضع المراقبة.")

    try:
        while True:
            time.sleep(CHECK_INTERVAL)
            if not is_running():
                print("⚠️  [GUARD] اكتشاف توقف السكريبت! إعادة التشغيل الآن...")
                if process:
                    try:
                        process.terminate()
                    except:
                        pass
                process = start_script()
    except KeyboardInterrupt:
        print("\n🛑 إيقاف الحارس...")
        if process:
            process.terminate()

if __name__ == "__main__":
    main()
