"""Offline IPv4 bit layout for classroom use."""
import argparse
from pathlib import Path
from ipaddress import IPv4Address, IPv4Network


def ip_to_binary(ip_add):
    return ".".join(f"{octet:08b}" for octet in IPv4Address(ip_add).packed)


def describe(address, prefix):
    if not 0 <= prefix <= 32:
        raise ValueError("CIDR must be between 0 and 32")
    network = IPv4Network((IPv4Address(address), prefix), strict=False)
    return {"network": str(network), "binary": ip_to_binary(address),
            "network_bits": prefix, "host_bits": 32 - prefix}


def visualize_subnet(binary_ip, user_cidr, output=None):
    if output is not None:
        import matplotlib
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    clean_binary = binary_ip.replace(".", "")
    colors = []
    for i in range(32):
        if i < user_cidr:
            colors.append("green")   # network bits
        else:
            colors.append("skyblue") # host bits

    fig, ax = plt.subplots(figsize=(10, 2))
    for i, bit in enumerate(clean_binary):
        ax.add_patch(plt.Rectangle((i, 0), 0.8, 1, color=colors[i]))
        ax.text(i + 0.4, 0.5, bit, color='white' if i < user_cidr else 'black', ha='center', va='center', fontweight='bold')

    plt.xlim(0, 32)
    plt.ylim(0, 1)
    plt.title(f"SUBNET MAP (CIDR /{user_cidr}) - Green: Network | Blue: Host")
    plt.axis('off')
    try:
        if output is None:
            plt.show()
        else:
            with output.open("xb") as stream:
                fig.savefig(stream, format="png", dpi=150, bbox_inches="tight")
    finally:
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("address", nargs="?")
    parser.add_argument("prefix", nargs="?", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--png", type=Path, help="save a new PNG file without opening a window")
    mode.add_argument("--text", action="store_true", help="skip the optional chart")
    args = parser.parse_args()
    try:
        address = args.address or input("IPv4 address: ").strip()
        prefix = args.prefix if args.prefix is not None else int(input("CIDR: "))
        info = describe(address, prefix)
    except (ValueError, EOFError) as exc:
        parser.error(str(exc))
    for key, value in info.items():
        print(f"{key}: {value}")
    if not args.text:
        try:
            visualize_subnet(info["binary"], prefix, args.png)
        except OSError:
            parser.error("Choose a new writable output file")
        except ImportError:
            parser.error("Install matplotlib for charts or use --text")


if __name__ == "__main__":
    main()
