"""Interactive, single-host connectivity check. No shell interpolation."""
from ipaddress import ip_address
import platform
import re
import subprocess


def validated_host(value):
    target = value.strip()
    if not target or "%" in target or len(target) > 253:
        raise ValueError("Enter one IP address or DNS hostname")
    try:
        return str(ip_address(target))
    except ValueError:
        label = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
        if re.fullmatch(r"[\d.]+", target) or not all(
            re.fullmatch(label, part) for part in target.split(".")
        ):
            raise ValueError("Enter one IP address or DNS hostname") from None
        return target


def single_ping():
    try:
        target = validated_host(input("Enter the IP or Domain to ping: "))
    except (EOFError, ValueError):
        print("Enter one valid IP address or DNS hostname")
        return 2
    flag = "-n" if platform.system() == "Windows" else "-c"
    try:
        result = subprocess.run(["ping", flag, "1", target], shell=False, timeout=10, check=False)
    except (OSError, subprocess.TimeoutExpired):
        print("Connectivity check unavailable or timed out")
        return 2
    if result.returncode:
        print("No successful reply reported")
        return 1
    print("Ping completed successfully")
    return 0


if __name__ == "__main__":
    raise SystemExit(single_ping())
