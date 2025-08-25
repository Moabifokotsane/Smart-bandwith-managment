import psutil

def get_network_usage():
    counters = psutil.net_io_counters()
    sent = counters.bytes_sent
    recv = counters.bytes_recv
    return sent, recv  # integers (bytes)

def bytes_to_mb(num_bytes):
    try:
        num_bytes = float(num_bytes)  # force conversion to number
    except (ValueError, TypeError):
        return 0.0
    return round(num_bytes / (1024 * 1024), 2)
