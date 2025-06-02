import re

url = input("URL: ").strip()
#username = url.removeprefix("https://twitter.com/")
#username = re.sub(r"^(https?://)?(www\.)?twitter\.com/","",url)
#print(username)

if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9]+)",url, re.IGNORECASE):
        print(f"Username is: {matches.group(1)}")




# https://twitter.com/danielalvesaraujo
