from pathlib import Path
from collections import defaultdict, namedtuple, Counter

current_dir = Path(__file__).parent

LogEntry = namedtuple('LogEntry', ['date', 'time', 'level', 'message'])

def parse_log_line(line: str):
    parts = line.split(' ', 3)
    if len(parts) == 4:
        return LogEntry(*parts)
    return None
    
def read_lines(file_path):
    try:
        with open(file_path, 'r', encoding="utf-8") as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        print(f"File not found: {file_path}")


def load_logs(path: str):
    lines = []

    # Use generator to read lines from the file
    for line in read_lines(current_dir / path):
        parsed_line = parse_log_line(line)
        if parsed_line:
            lines.append(parsed_line)
    return lines

def filter_logs_by_level(logs, level):
    list_per_level = []
    for log in logs:
        if log.level.upper() == level.upper():
            list_per_level.append(f"{log.date} {log.time} -  {log.message}")
    print(f"Details for level '{level.upper()}':")
    return "\n".join(list_per_level)

def count_logs_by_level(logs):
    logs_by_level = defaultdict(int)

    for log in logs:
        logs_by_level[log.level.upper()] += 1
    return logs_by_level

def display_log_counts(counts: dict):
    print(f"{'Level':<10}| {'Count':<5}")
    print(f"{'-'*10}| {'-'*5}")

    for level, count in counts.items():
        print(f"{level:<10}| {count:<5}")

