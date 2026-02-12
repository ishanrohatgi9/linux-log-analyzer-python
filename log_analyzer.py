def analyze_log(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0

    with open(file_path, "r") as log_file:
        for line in log_file:
            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

    print("Log Analysis Report")
    print("-------------------")
    print(f"Errors: {error_count}")
    print(f"Warnings: {warning_count}")
    print(f"Info messages: {info_count}")

if __name__ == "__main__":
    analyze_log("sample.log")
