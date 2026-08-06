from handlers import load_logs, count_logs_by_level, display_log_counts, filter_logs_by_level
import sys


def main():
    if len(sys.argv) >= 2:
        logs = load_logs(sys.argv[1])
        counts = count_logs_by_level(logs)
        display_log_counts(counts)
        if len(sys.argv) == 3:
            filtered_logs = filter_logs_by_level(logs, sys.argv[2])
            print(filtered_logs)


if __name__ == "__main__":
    main()