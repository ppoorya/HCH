import generateGame

STOCKFISH_PATH = "./stockfish/stockfish-ubuntu-x86-64-avx2" 
OUTPUT_PGN_FILE = "stockfish_diverse_data.pgn"
NUM_GAMES_TO_GENERATE = 10000 
STOCKFISH_EVAL_DEPTH = 1
RANDOM_MOVE_LIMIT = 15 # تا حرکت ۱۵ تصادفی‌سازی اعمال می‌شود

generateGame.extract_fens_from_pgn( STOCKFISH_PATH, OUTPUT_PGN_FILE, NUM_GAMES_TO_GENERATE, STOCKFISH_EVAL_DEPTH  )