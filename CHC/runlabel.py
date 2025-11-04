import numpy as np
from lebal import label_fens_with_engine  # فایل تابع لیبل‌زن
import os

STOCKFISH_PATH = "./stockfish/stockfish-ubuntu-x86-64-avx2"   # مسیر صحیح استاک‌فیش
FEN_FILE = "fens_dataset_0.npz"

# 🔹 اول بررسی کنیم فایل وجود داره
if not os.path.exists(FEN_FILE):
    raise FileNotFoundError(f"فایل FEN پیدا نشد: {FEN_FILE}")

# 🔹 لود آرایه FENها از npz
data = np.load(FEN_FILE, allow_pickle=True)
fens = data["fens"]

print(f"📦 تعداد FENها: {len(fens)}")
print(f"🔹 نمونه اول: {fens[0]}")

# 🔹 حالا بفرست برای لیبل‌گذاری
label_fens_with_engine(
    stockfish_path=STOCKFISH_PATH,
    fens=fens,
    depth=5,
    save_path="labeled_data.jsonl"
)
