
import chess
import chess.pgn
import io
import preproData as pd
# --- PGN شما ---
pgn = """
[Event "?"]
[Site "?"]
[Date "????.??.??"]
[Round "?"]
[White "Stockfish_W"]
[Black "Stockfish_B"]
[Result "0-1"]
[WhiteElo "3400"]
[BlackElo "3400"]

1. e4 e5 2. Bc4 Nf6 3. Nc3 Bc5 4. Nf3 d6 5. Bb5+ c6 6. Be2 O-O 7. d3 Qb6 8. O-O a5 9. Na4 Qc7 10. Nxc5 dxc5 11. b3 a4 12. bxa4 Rxa4 13. c4 Ra8 14. Bb2 Re8 15. a4 Bg4 16. Nh4 Bxe2 17. Qxe2 g6 18. f4 Nbd7 19. fxe5 Nh5 20. Nf5 Nxe5 21. Nh6+ Kf8 22. Bxe5 Rxe5 23. Nxf7 Re7 24. Nd6+ Kg8 25. e5 Qxd6 26. Qxh5 Qd4+ 27. Kh1 gxh5 28. Rf8+ Rxf8 29. Rg1 Qxg1+ 30. Kxg1 Ref7 31. e6 Rf1# 0-1
"""

# --- استخراج FEN بعد از حرکت 13 ---
game = chess.pgn.read_game(io.StringIO(pgn))
board = game.board()

move_count = 0
target_move = 13  # حرکت 13 (کامل)

for move in game.mainline_moves():
    board.push(move)
    move_count += 1
    # هر دو حرکت سفید و سیاه یک "دور" کامل می‌کنند
    if move_count == target_move * 2:  # 13 حرکت سفید + 13 حرکت سیاه
        break

# --- خروجی FEN ---
fen_after_move_13 = board.fen()
# print("FEN بعد از حرکت 13 (13...Ra8):")
# print(fen_after_move_13)

matrix = pd.fen_to_matrix_44_channels(fen_after_move_13, 0.5, 0.5)
print(matrix)