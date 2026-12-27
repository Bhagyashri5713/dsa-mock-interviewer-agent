# config.py
# Central configuration for the Mock Interviewer Agent

# ─── Model Settings ───────────────────────────────────
MODEL_NAME       = "openai/gpt-oss-120b"
MAX_TOKENS       = 1000
TEMPERATURE      = 0.7
MAX_ITERATIONS   = 10

# ─── Interview Settings ───────────────────────────────
TOTAL_QUESTIONS  = 3
MAX_HINTS        = 2    # max hints per question

# ─── Display Settings ─────────────────────────────────
DEBUG            = False   # True = show tool calls
SEPARATOR        = "─" * 60

# ─── Scoring Thresholds ───────────────────────────────
SCORE_EXCELLENT  = 8
SCORE_GOOD       = 6
SCORE_AVERAGE    = 4