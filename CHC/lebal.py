import chess
import chess.engine
import numpy as np
import json

def label_fens_with_engine(stockfish_path, fens, depth=20, save_path="labeled_data.jsonl"):
    engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)
    
    with open(save_path, "w", encoding="utf-8") as f_out:
        for i, fen in enumerate(fens):
            try:
                board = chess.Board(fen)
            except Exception:
                print(f"⚠️ Invalid FEN at index {i}: {fen}")
                continue

            try:
                info = engine.analyse(board, chess.engine.Limit(depth=depth))
                score_cp = info["score"].white().score(mate_score=10000)  # always from white's perspective

                # تبدیل به احتمال بین 0 تا 1
                eval_prob_white = 1 / (1 + np.exp(-score_cp / 400.0))
                eval_prob_black = 1 - eval_prob_white

                result = engine.play(board, chess.engine.Limit(depth=depth))
                best_move = result.move.uci() if result.move else None

                record = {
                    "fen": fen,
                    "best_move": best_move,
                    "eval": [float(eval_prob_white), float(eval_prob_black)],
                    "king_safety": [0, 0],
                    "piece_activity": [0, 0],
                    "pawn_structure": [0, 0],
                    "strategic_depth": [0, 0],
                }
                f_out.write(json.dumps(record, ensure_ascii=False) + "\n")

            except Exception as e:
                print(f"⚠️ Error analyzing FEN {i}: {e}")
                continue

            if (i+1) % 100 == 0:
                print(f"✅ {i+1}/{len(fens)} positions labeled")

    engine.quit()
    print(f"\n✅ Finished! Saved to {save_path}")
