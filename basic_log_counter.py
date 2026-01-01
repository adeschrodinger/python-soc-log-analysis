log_file = open("auth.log", "r")

failed_count = 0

for line in log_file:
    if "failed_login" in line:
        failed_count = failed_count + 1

print("the number of failed logins:", failed_count)

if failed_count > 3:
	print("ALERT! too many failed logins")
else:
	print("login is normal")


log_file.close()
