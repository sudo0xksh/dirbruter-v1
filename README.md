# 📂🔥 DirBruter v1 🔥📂

DirBruter v1 is a simple Python CLI tool that brute-forces directories and files on a target website
using a wordlist and HTTP requests 😈🌐

If a directory exists, this tool will find it.
If it doesn’t, it moves on without crying.

---

## 👀 Overview

Websites love hiding things.
Admin panels, backups, old files, forgotten paths 👀

DirBruter v1 takes a target URL and a wordlist,
then tries each word as a directory or file path
to see what actually exists on the server.

Simple idea.
Very effective.

---

## 🚀 Features

- Brute-forces directories and files 📂  
- Uses a custom wordlist 📜  
- Detects interesting HTTP responses  
- Shows status codes like 200, 301, 302, 403 🧠  
- Optional output saving to a file 💾  
- Lightweight and easy to understand ⚡  

---

## ⚙️ How It Works

The tool reads each word from the wordlist,
appends it to the target URL,
and sends an HTTP GET request.

If the server responds with an interesting status code,
the path is printed.

If output saving is enabled,
results are written to a file automatically.

No smart tricks.
Just brute logic.

---

## 🧪 Usage

Run the tool exactly like this  
python dir_bruterv1.py -u <url> -w <wordlist> [-o <output.txt>]

Example without saving output  
python dir_bruterv1.py -u https://example.com -w wordlist.txt

Example with output file  
python dir_bruterv1.py -u https://example.com -w wordlist.txt -o results.txt

The tool will print results live as it scans 😎

---

## 📤 Example Output

https://example.com/admin ---> 200  
https://example.com/login ---> 302  
https://example.com/backup ---> 403  

Bruteforce Completed.

---

## 📦 Requirements

- Python 3.x  
- requests library  

Install requests if needed  
pip install requests

---

## 🧠 What You Learn From This Project

- Directory brute-forcing basics  
- Wordlist-based recon  
- Understanding HTTP response codes  
- Automating recon with Python  
- Why hidden paths matter in security  

---

## 🗿 Final Words

Websites hide.
Wordlists reveal.
Servers respond.

If you can brute smartly,
you can find interesting things 🔥📂
