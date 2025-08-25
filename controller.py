import subprocess

# Example: Limit eth0 to 1Mbps (Linux, tcconfig)
def limit_bandwidth(interface="eth0", rate="1Mbps"):
    command = f"tcset {interface} --rate {rate}"
    subprocess.run(command, shell=True)

# Example: Reset limits
def reset_bandwidth(interface="eth0"):
    command = f"tcdel {interface} --all"
    subprocess.run(command, shell=True)

