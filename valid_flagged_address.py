import re

# assign log_file to a srtring containing the log data
log_file = "eraab 2026-05-10 06:03:41 192.168.152.148 \niuduike 2026-05-09 06:46:40 192.168.22.115 \nsmartell 2026-05-09 19:30:32"

# assign pattern to a regular expression that matches valid IP addresses
pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"

# using re.findall() on pattern and log_file, assign valid_IP_addresses to the output
valid_IP_addresses = re.findall(pattern, log_file)

# assign flagged_IP_addresses to a list of IP addresses that have been flagged
flagged_IP_addresses = ["192.168.190.178",
                        "192.168.96.200", "192.168.174.117", "192.168.168.144"]

# start of iterative statement
for address in valid_IP_addresses:
    # conditinal starts here
    # if address belongs to flagged_IP_addresses, display the message
    if address in flagged_IP_addresses:
        print("The IP address", address,
              "has been flagged for further analysis.")

# otherwise, display the message that the address does not require further analysis
    else:
        print("The IP address", address, "does not require further analysis.")
