def run_safety_checks(file_path):
    warnings = []

    with open(file_path, "r", errors="ignore") as f:
        code = f.read()

        if "while True" in code and "sleep" not in code:
            warnings.append("Infinite loop without sleep detected")

        if "joint" in code and "-3.14" in code:
            warnings.append("Possible unsafe joint angle detected")

    return warnings
