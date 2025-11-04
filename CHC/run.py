from fen import extract_and_save_fens

pgn_file = "stockfish_diverse_data.pgn"
output_prefix = "fens_dataset"

extract_and_save_fens(
    pgn_path='stockfish_diverse_data.pgn',
    output_prefix=output_prefix,
    batch_size=5000,   # هر فایل شامل ۵۰۰۰ موقعیت
    max_games=50       # فقط برای تست – بعداً می‌تونی حذفش کنی
)
