import shutil

threshold = 80
total, used, free = shutil.disk_usage("/")
usage_percent = used * 100 // total

if usage_percent > threshold:
    print(f"Warning: Disk usage is above {threshold}%! Current: {usage_percent}%")
else:
    print(f"Disk usage is normal: {usage_percent}%")
