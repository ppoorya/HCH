import numpy as np
import chess
import os

# کانال‌های ورودی 12 تایی (فقط مهره‌ها)
TOTAL_INPUT_CHANNELS = 12 
BOARD_SIZE = 8

def batch_fens_to_matrix(batch_fens):
    """
    تبدیل یک لیست FEN به ماتریس 12 کاناله برای یک batch.
    این ماتریس فقط حاوی موقعیت 12 نوع مهره (6 سفید، 6 سیاه) است.

    خروجی shape: (batch_size, 8, 8, 12)
    """
    batch_size = len(batch_fens)
    
    # تعریف ماتریس با 12 کانال.
    matrix = np.zeros((batch_size, BOARD_SIZE, BOARD_SIZE, TOTAL_INPUT_CHANNELS), dtype=np.float32)

    for idx, fen in enumerate(batch_fens):
        try:
            board = chess.Board(fen)
        except ValueError:
            # اگر FEN نامعتبر بود، این نمونه را رد می‌کنیم
            print(f"هشدار: FEN نامعتبر در شاخص {idx}. رد شد.")
            continue 

        # --- 1. کانال‌های مهره (0-11) ---
        for square in chess.SQUARES:
            piece = board.piece_at(square)
            if piece:
                piece_type = piece.piece_type - 1  # پیاده=0 تا شاه=5
                color_offset = 0 if piece.color == chess.WHITE else 6 # سفید 0-5، سیاه 6-11
                channel = piece_type + color_offset
                
                rank, file = chess.square_rank(square), chess.square_file(square)
                
                # پر کردن داده در ماتریس
                matrix[idx, rank, file, channel] = 1.0
                
    return matrix


