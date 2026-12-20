# Valid Flagged IP Address Checker

A lightweight Python script built during a lab in **Course 7: Automate Cybersecurity Tasks with Python**, part of the **Google Cybersecurity Professional Certificate**. It extracts IP addresses from log data using regular expressions and checks each address against a list of flagged IPs to determine whether it requires further analysis.

## How to use

1. Clone this repo
2. Make sure Python 3 is installed (no external dependencies required — it uses only the built-in `re` module)
3. Run the script by typing `python valid_flagged_address.py` in the terminal

The script scans the `log_file` string for IP addresses, compares each one against `flagged_IP_addresses`, and prints whether it has been flagged for further analysis.

## Features

- [Regex extraction]: pulls IPv4-formatted addresses out of log text with `re.findall()`, skipping entries that do not contain an IP
- [Flagged IP matching]: checks every extracted address against a configurable `flagged_IP_addresses` list
- [Clear status output]: prints a readable message for each address indicating whether further analysis is needed
- [No external dependencies]: built solely with Python's standard library (`re`), so it runs right out of the box

## Programming Language

- Python

## Development Tools

- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
valid_flagged_address/
├── valid_flagged_address.py
└── README.md
```

## Example

Terminal output:

```text
The IP address 192.168.152.148 does not require further analysis.
The IP address 192.168.22.115 does not require further analysis.
```

## Author

**Raha Algethami**

Computer Engineering Student<br>
Saudi Arabia