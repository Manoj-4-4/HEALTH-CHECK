import psutil

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80


def check_cpu():
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}%")
    if cpu > CPU_THRESHOLD:
        print("🚨 CPU ALERT!")
    return cpu


def check_memory():
    memory = psutil.virtual_memory()
    mem_percent = memory.percent
    print(f"Memory Usage: {mem_percent}%")
    if mem_percent > MEMORY_THRESHOLD:
        print("🚨 MEMORY ALERT!")
    return mem_percent


def check_disk():
    disk = psutil.disk_usage("/")
    disk_percent = disk.percent
    print(f"Disk Usage: {disk_percent}%")
    if disk_percent > DISK_THRESHOLD:
        print("🚨 DISK ALERT!")
    return disk_percent


def main():
    print("=== SYSTEM HEALTH CHECK ===")
    check_cpu()
    check_memory()
    check_disk()
    print("===========================")


if __name__ == "__main__":
    main()
