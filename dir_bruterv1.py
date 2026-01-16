import sys
import requests

print("=========================================")
print("Welcome to DirBruter v1\n")

# Allowed argument lengths: 5 or 7
if len(sys.argv) not in [5, 7]:
    print("Usage: python dir_bruterv1.py -u <url> -w <wordlist> [-o <output.txt>]")
    sys.exit()

# Extract values
url = sys.argv[2]
wordlist_file = sys.argv[4]

# Handle output flag
save_output = False
if len(sys.argv) == 7 and sys.argv[5] == "-o":
    save_output = True
    output_file = sys.argv[6]

# Read wordlist
with open(wordlist_file, "r") as f:
    words = f.readlines()

# Start scanning
for word in words:
    w = word.strip()

    full_url = url.rstrip("/") + "/" + w

    try:
        resp = requests.get(full_url)
    except:
        continue

    code = resp.status_code

    if code in [200, 301, 302, 403]:
        print(full_url, "--->", code)

        if save_output:
            with open(output_file, "a") as out:
                out.write(full_url + " ---> " + str(code) + "\n")

if save_output:
    print("\nSaved results to:", output_file)

print("\n=========================================")
print("Bruteforce Completed")
print("Developed by sudo_0xksh")
