import numpy as np

# فایل‌های ذخیره‌شده
fen_file = "fens_dataset_0.npz"
labeled_file = "fens_labeled_0.npz"

# بارگذاری فایل‌ها
fens_data = np.load(fen_file, allow_pickle=True)
labeled_data = np.load(labeled_file, allow_pickle=True)

# استخراج محتوا
fens = fens_data["fens"]
labels = labeled_data["labels"]

print(f"✅ Loaded {len(fens)} FENs and {len(labels)} labels.")
print(f"🔹 First FEN: {fens[0]}")
print(f"🔹 First label: {labels[0]:.4f}")
