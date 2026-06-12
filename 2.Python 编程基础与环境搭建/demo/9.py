from urllib.request import urlopen

with urlopen("https://example.com", timeout=10) as response:
    html = response.read().decode("utf-8")
    print(html[:100])