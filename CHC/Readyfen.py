import chess
import chess.pgn
import io
import generateGame as dd

# فایل PGN با 50000 بازی
pgn_file_path = "games.pgn"

# اندازه batch
BATCH_SIZE = 40

def batch_from_pgn(pgn_path, batch_size=BATCH_SIZE):
    batch_fens = []

    with open(pgn_path, 'r') as f:
        while True:
            game = chess.pgn.read_game(f)
            if game is None:
                break

            board = game.board()
            for move in game.mainline_moves():
                board.push(move)
                batch_fens.append(board.fen())

                # هر وقت batch_size رسید، yield بده
                if len(batch_fens) == batch_size:
                    yield dd.batch_fens_to_matrix(batch_fens)
                    batch_fens = []

    # باقی مانده آخرین batch
    if batch_fens:
        yield dd.batch_fens_to_matrix(batch_fens)
