log_file = open("auth.log", "r")

log_count = 0

for line in log_file:
   if "failed_login" in line:
      log_count = log_count + 1

log_file.close()

print("the total number of failed logins:", log_count)


if log_count < 2:
   print("failed attempt", log_count)
else:
   print("ALERT! too many failed attempt")
