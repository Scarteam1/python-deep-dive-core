from .Network.Latency import check_ping_ms

def ping():
    speed = check_ping_ms()
    return speed