import re
from collections import Counter
from pathlib import Path


ERROR_PATTERN = re.compile(r"\bERROR\b", re.IGNORECASE)
WARN_PATTERN = re.compile(r"\bWARN(?:ING)?\b", re.IGNORECASE)
TIMEOUT_PATTERN = re.compile(r"timeout|timed out", re.IGNORECASE)
HTTP_5XX_PATTERN = re.compile(r"\s5\d{2}\s")


def read_log_file(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    return path.read_text(encoding="utf-8")


def analyze_content(content: str) -> dict:
    lines = content.splitlines()

    return {
        "line_count": len(lines),
        "error_count": len(ERROR_PATTERN.findall(content)),
        "warning_count": len(WARN_PATTERN.findall(content)),
        "timeout_count": len(TIMEOUT_PATTERN.findall(content)),
        "http_5xx_count": len(HTTP_5XX_PATTERN.findall(content)),
    }


def most_common_messages(content: str, limit: int = 5):
    messages = []

    for line in content.splitlines():
        if " - " in line:
            messages.append(line.split(" - ", 1)[1])
        else:
            messages.append(line)

    return Counter(messages).most_common(limit)


def analyze_log_file(file_path: str) -> dict:
    content = read_log_file(file_path)

    return {
        "summary": analyze_content(content),
        "top_messages": most_common_messages(content),
    }


if __name__ == "__main__":
    sample_path = "../examples/application.log"
    print(analyze_log_file(sample_path))