import requests
import random

# Sample list of User-Agents
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/115.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Gecko/20100101 Firefox/115.0",
    "Mozilla/5.0 (Linux; Android 12; SM-G991U) AppleWebKit/537.36 Chrome/115.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 Safari/604.1",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Edge/115.0.0.0"
]

def get_random_headers():
    return {'User-Agent': random.choice(USER_AGENTS)}

def check_exposure(base_url):
    targets = [
        '.git/config', '.git/HEAD', '.git/index',
        'docker-compose.yaml', 'docker-compose.yml',
        'info.php','robots.txt','wp-sitemap.xml','wp-login.php'
    ]

    directories = [
        'config/', 'backup/', '.env/', 'dev/', 'tmp/',
        'logs/', 'private/', 'admin/', 'db/', 'secret/',
        'uploads/', 'storage/'
    ]

    # Check for exposed files
    for target in targets:
        url = f'{base_url.rstrip("/")}/{target}'
        try:
            response = requests.get(url, headers=get_random_headers(), timeout=5)
            if response.status_code == 200:
                print(f'[+] Found exposed: {url} (Size: {len(response.content)} bytes)')
            elif response.status_code == 403:
                print(f'[-] Forbidden: {url}')
            elif response.status_code == 404:
                print(f'[ ] Not Found: {url}')
            else:
                print(f'[?] {url} returned status code {response.status_code}')
        except requests.RequestException as e:
            print(f'[!] Error checking {url} -> {e}')

    print('\n--- Directory Enumeration ---\n')
    for dir_name in directories:
        url = f'{base_url.rstrip("/")}/{dir_name}'
        try:
            response = requests.get(url, headers=get_random_headers(), timeout=5)
            if response.status_code == 200:
                print(f'[+] Accessible directory: {url}')
            elif response.status_code == 403:
                print(f'[-] Forbidden: {url}')
            elif response.status_code == 404:
                print(f'[ ] Not Found: {url}')
            else:
                print(f'[?] {url} returned status code {response.status_code}')
        except requests.RequestException as e:
            print(f'[!] Error checking {url} -> {e}')

# Example usage
if __name__ == '__main__':
    target_host = input("Enter target host (e.g., https://example.com): ").strip()
    check_exposure(target_host)
