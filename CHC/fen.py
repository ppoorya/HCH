import chess.pgn
import numpy as np
import os

def extract_and_save_fens(pgn_path, output_prefix, batch_size=5000, max_games=None):
    """
    Extracts all positions (FENs) from a PGN and saves them in batches (.npz files).
    """
    if not os.path.exists(pgn_path):
        raise FileNotFoundError(f"❌ File not found: {pgn_path}")

    fens = []
    game_counter = 0
    batch_counter = 0

    with open(pgn_path, "r", encoding="utf-8") as f:
        while True:
            game = chess.pgn.read_game(f)
            if game is None:
                break

            game_counter += 1
            board = game.board()
            for move in game.mainline_moves():
                board.push(move)
                fens.append(board.fen())

                # ذخیره هر batch
                if len(fens) >= batch_size:
                    output_file = f"{output_prefix}_{batch_counter}.npz"
                    np.savez_compressed(output_file, fens=np.array(fens, dtype=object))
                    print(f"💾 Saved {len(fens)} FENs to {output_file}")
                    fens = []
                    batch_counter += 1

            if max_games and game_counter >= max_games:
                break

    # ذخیره باقی‌مانده
    if fens:
        output_file = f"{output_prefix}_{batch_counter}.npz"
        np.savez_compressed(output_file, fens=np.array(fens, dtype=object))
        print(f"💾 Saved {len(fens)} remaining FENs to {output_file}")

    print(f"✅ Finished extracting {game_counter} games from {pgn_path}")
