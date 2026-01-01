log_file = open("auth.log", "r")



failed_ips = {}  # dictionary to store IP counts

for line in log_file:
    if "Failed password" in line:
        # Split line into words
        parts = line.split()
        # Find the index of "from" and get the next word (the IP)
        ip_index = parts.index("from") + 1
        ip = parts[ip_index]

        # Count the failed attempts per IP
        if ip in failed_ips:
            failed_ips[ip] += 1
        else:
            failed_ips[ip] = 1

log_file.close()

# Print the results
print("Failed login attempts per IP:")
for ip, count in failed_ips.items():
    print(ip, ":", count)
