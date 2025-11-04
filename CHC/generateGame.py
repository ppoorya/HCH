import chess
import chess.engine
import chess.pgn
import os
import random
import numpy as np
import time

# --- تنظیمات ---
TOP_MOVES_COUNT = 3
RANDOM_MOVE_LIMIT = 15
EVAL_FALLBACK_THRESHOLD = 5

# def format_eval_comment(score_obj) -> str:
#     if score_obj is None:
#         return "{EV:0.5000/0.5000}"

#     try:
#         # اگر مات است
#         if score_obj.is_mate():
#             mate_score = score_obj.mate()
#             # اگه سفید در حال مات کردن باشه → احتمال 1.0
#             white_prob = 1.0 if mate_score > 0 else 0.0
#         else:
#             # اگر امتیاز معمولی است (centipawn)
#             cp_score = score_obj.score()
#             if cp_score is None:
#                 white_prob = 0.5
#             else:
#                 # تبدیل امتیاز به احتمال با sigmoid
#                 sigmoid_val = 1.0 / (1.0 + np.exp(-cp_score / 400.0))
#                 white_prob = round(sigmoid_val, 4)
#     except Exception as e:
#         print("Error in format_eval_comment:", e, flush=True)
#         white_prob = 0.5  # fallback امن

#     black_prob = round(1.0 - white_prob, 4)
#     return f"{{EV:{white_prob:.4f}/{black_prob:.4f}}}"

def generate_stockfish_pgn(stockfish_path, output_file, num_games, depth):
    """
    Generates multiple self-play games between two Stockfish instances,
    saving evaluations as PGN comments.
    """

    if os.path.exists(output_file):
        os.remove(output_file)

    try:
        print(f"🚀 Starting Stockfish engine at depth {depth} ...")
        engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)
        engine.configure({"Threads": 1, "Hash": 512})

        for game_idx in range(1, num_games + 1):
            board = chess.Board()
            game = chess.pgn.Game()
           
            
            
            game.headers["White"] = "Stockfish_W"
            game.headers["Black"] = "Stockfish_B"
            game.headers["WhiteElo"] = "3400"
            game.headers["BlackElo"] = "3400"

            node = game
            consecutive_eval_failures = 0

            while not board.is_game_over(claim_draw=True) and board.fullmove_number < 150:
                eval_score_found = False
                move = None

                try:
                    # --- مرحله‌ی ۱: حرکات متنوع تا حرکت 15ام ---
                    if board.fullmove_number <= RANDOM_MOVE_LIMIT:
                        info_list = engine.analyse(board, chess.engine.Limit(depth=depth), multipv=TOP_MOVES_COUNT)
                        if info_list:
                            moves = []
                            scores = []
                            for item in info_list:
                                if "pv" in item and item["pv"]:
                                    moves.append(item["pv"][0])
                                if "score" in item:
                                    s = item["score"].relative
                                    scores.append(s.score() if not s.is_mate() else (10000 if s.mate() > 0 else -10000))
                            if moves:
                                # انتخاب deterministic بهترین حرکت یا softmax اگر می‌خوای
                                top_k = min(3, len(moves))
                                sorted_indices = np.argsort(scores)[::-1][:top_k]
                                move = moves[sorted_indices[0]]  # فقط بهترین حرکت برای deterministic
                               

                    # حالت بعد از RANDOM_MOVE_LIMIT
                    else:
                        info = engine.analyse(board, chess.engine.Limit(depth=depth))
                        if info and "pv" in info and info["pv"]:
                            move = info["pv"][0]
                           

                    # --- fallback امن اگر به هر دلیلی move هنوز None است ---
                    if move is None:
                        info = engine.analyse(board, chess.engine.Limit(depth=depth))
                        if info and "pv" in info and info["pv"]:
                            move = info["pv"][0]
                          

                    # --- ثبت حرکت ---
                    node = node.add_variation(move)
                    
                    board.push(move)
                   
                except Exception as e:
                    consecutive_eval_failures += 1
                    print(f"⚠️ تحلیل شکست خورد ({e}), تلاش مجدد ...")
                    time.sleep(0.5)
                    continue

                # اگر چند بار پشت سر هم ارزیابی شکست خورد
                if not eval_score_found and consecutive_eval_failures >= EVAL_FALLBACK_THRESHOLD:
                    print(f"  [WARNING] Game {game_idx}: too many evaluation failures. Skipping...")
                    game.headers["Result"] = "1/2-1/2"
                    break

                # اگر هیچ حرکتی پیدا نشد، یک حرکت تصادفی از حرکات قانونی بزن
                if move is None:
                    # گرفتن بهترین حرکت از Stockfish همیشه
                    print('non .........!')
                    info = engine.analyse(board, chess.engine.Limit(depth=depth))
                    if info and "pv" in info and info["pv"]:
                        move = info["pv"][0]  # همیشه بهترین حرکت
                        
                   

                    # --- ثبت حرکت و ادامه ---
                    node = node.add_variation(move)
                    
                    board.push(move)

            # --- پایان بازی ---
            if board.is_game_over():
                game.headers["Result"] = board.result()
            else:
                game.headers["Result"] = "1/2-1/2"

            # --- ذخیره در فایل ---
            with open(output_file, "a", encoding="utf-8") as f:
                f.write(str(game) + "\n\n")

            if game_idx % 5 == 0 or game_idx == num_games:
                print(f"✅ بازی {game_idx}/{num_games} ذخیره شد.")

        print(f"\n🎯 تولید کامل شد. {num_games} بازی در فایل '{output_file}' ذخیره شدند.")

    except FileNotFoundError:
        print(f"\n❌ خطا: فایل اجرایی Stockfish در مسیر '{stockfish_path}' یافت نشد.")
    finally:
        if "engine" in locals():
            engine.quit()


# --- مثال استفاده ---
# STOCKFISH_PATH = "C:/path/to/stockfish.exe"
# OUTPUT_PGN_FILE = "stockfish_selfplay.pgn"
# NUM_GAMES = 10
# DEPTH = 5
# generate_stockfish_pgn(STOCKFISH_PATH, OUTPUT_PGN_FILE, NUM_GAMES, DEPTH)
