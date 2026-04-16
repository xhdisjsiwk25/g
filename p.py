import subprocess
import sys

print("=" * 50)
print("🚀 جاري تثبيت المكتبات المطلوبة للبوت...")
print("=" * 50)

# قائمة جميع المكتبات المطلوبة
libraries = [
    "pyrogram",
    "kvsqlite",
    "telethon",
    "pyromod",
    "cryptg"
]

for lib in libraries:
    print(f"\n📦 جاري تثبيت {lib}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", lib])
        print(f"✅ تم تثبيت {lib} بنجاح")
    except Exception as e:
        print(f"❌ فشل تثبيت {lib}: {e}")

print("\n" + "=" * 50)
print("✅ تم تثبيت جميع المكتبات بنجاح!")
print("🎯 يمكنك الآن تشغيل البوت باستخدام: python main.py")
print("=" * 50)