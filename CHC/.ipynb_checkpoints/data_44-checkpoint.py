import numpy as np
import chess

def batch_fens_to_matrix(batch_fens, white_probs, black_probs):
    """
    تبدیل یک لیست FEN به ماتریس 44 کاناله برای یک batch
    خروجی shape: (batch_size, 8, 8, 44)
    
    اگر white_probs یا black_probs float پاس داده شد، خودش تبدیل به لیست طول batch می‌کند.
    """
    batch_size = len(batch_fens)
    matrix = np.zeros((batch_size, 8, 8, 44), dtype=np.float32)

    # --- تبدیل float به لیست ---
    if isinstance(white_probs, float):
        white_probs = [white_probs] * batch_size
    if isinstance(black_probs, float):
        black_probs = [black_probs] * batch_size

    for idx, fen in enumerate(batch_fens):
        board = chess.Board(fen)

        # --- 1. کانال‌های مهره (0-11) ---
        for square in chess.SQUARES:
            piece = board.piece_at(square)
            if piece:
                piece_type = piece.piece_type - 1
                color_offset = 0 if piece.color == chess.WHITE else 6
                channel = piece_type + color_offset
                rank, file = chess.square_rank(square), chess.square_file(square)
                matrix[idx, rank, file, channel] = 1.0

        # --- 2. کانال‌های احتمال برد (12-13) ---
        matrix[idx, :, :, 12] = white_probs[idx]  # float تکرار شده روی همه خانه‌ها
        matrix[idx, :, :, 13] = black_probs[idx]  # float تکرار شده روی همه خانه‌ها

        # --- 3. کانال‌های استراتژیک (14-43) صفر می‌مانند ---
        # np.zeros از قبل انجام شده است

    return matrix
