# ─── Risk Thresholds ──────────────────────────────────────────────────────────
LOW_RISK_THRESHOLD = 0.35
MEDIUM_RISK_THRESHOLD = 0.60
HIGH_RISK_THRESHOLD = 0.80

# ─── Drift Detection ──────────────────────────────────────────────────────────
BASELINE_COMMIT_COUNT = 30          # commits used to build contributor baseline
DRIFT_WINDOW_SIZE = 10              # recent commits to compare against baseline
DRIFT_ALERT_THRESHOLD = 0.45        # cosine similarity drop that triggers alert

# ─── Feature Extraction ───────────────────────────────────────────────────────
MIN_CODE_LINES = 3                  # ignore diffs with fewer added lines
MAX_COMMIT_MESSAGE_LENGTH = 500

# ─── Scoring Weights ──────────────────────────────────────────────────────────
WEIGHT_TEXT_MODEL = 0.30
WEIGHT_CODE_MODEL = 0.40
WEIGHT_DRIFT_SCORE = 0.20
WEIGHT_HEURISTIC = 0.10

# ─── Supported Languages ──────────────────────────────────────────────────────
SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx",
    ".java", ".c", ".cpp", ".cs", ".go",
    ".rb", ".rs", ".php", ".swift", ".kt"
}
