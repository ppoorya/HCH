import json

def load_labeled_data(file_path, max_samples=None):
    fens = []
    best_moves = []
    evals = []
    
    with open(file_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if max_samples and i >= max_samples:
                break
            data = json.loads(line)
            fens.append(data["fen"])
            best_moves.append(data["best_move"])
            evals.append(data["eval"])
    
    return fens, best_moves, evals


# --- تست ---
fens, moves, evals = load_labeled_data("labeled_data.jsonl", max_samples=5)

print("🔹 نمونه FEN:", fens[0])
print("🔹 حرکت صحیح:", moves[0])
print("🔹 امتیاز:", evals[0])
