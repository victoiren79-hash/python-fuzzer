# Simple URL Parameter Fuzzer

A basic Python-based URL parameter fuzzer that injects payloads from a wordlist into a target URL and displays HTTP response status codes.

---

## Features

- Reads payloads from a wordlist
- Injects payloads into a URL using `FUZZ` marker
- Sends HTTP requests using `requests`
- Displays response status codes

---

## How to use it
python fuzzer.py --url "https://example.com/search?q=FUZZ" --wordlist payloads.txt

-- 

## Requirements

- Python 3
- requests library

Install dependency:

```bash
pip install requests
