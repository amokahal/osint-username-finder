import requests

sites = [
    "https://github.com/{}",
    "https://twitter.com/{}",
    "https://instagram.com/{}"
]

username = input("Enter username to search: ")

for site in sites:
    url = site.format(username)
    response = requests.get(url)
    if response.status_code == 200:
        print(f"[FOUND] {url}")
    else:
        print(f"[NOT FOUND] {url}")
