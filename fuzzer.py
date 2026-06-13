import argparse
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--url", required=True)
parser.add_argument("--wordlist", required=True)
args = parser.parse_args()

with open(args.wordlist) as file:
  for payload in file:
      payload = payload.strip()
      full = args.url.replace("FUZZ", payload)

      try:
        data = requests.get(full)
        print("Payload: ", payload)
        print("Status code: ", data.status_code)

      except requests.exceptions.RequestException as e:
        print("Request failed: ", e)



