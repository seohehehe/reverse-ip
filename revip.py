import requests
from bs4 import BeautifulSoup
from colorama import init, Fore, Style
import time
import os

# Inisialisasi colorama
init()

# Watermark
WATERMARK = "https://t.me/bapakgacor"

def reverse_ip_lookup(ip, max_pages=5):
    print(f"{Fore.CYAN}Memproses IP: {ip}{Style.RESET_ALL}")
    domains = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    }

    try:
        for page in range(1, max_pages + 1):
            url = f"https://rapiddns.io/sameip/{ip}?page={page}"
            response = requests.get(url, headers=headers, timeout=12)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            table = soup.find('table', class_='table') or soup.find('table')
            if not table:
                if page == 1:
                    print(f"{Fore.YELLOW}  Tidak ditemukan hasil untuk IP ini{Style.RESET_ALL}")
                break

            rows = table.find_all('tr')[1:]
            if not rows:
                break

            page_domains = 0
            for row in rows:
                cols = row.find_all('td')
                if len(cols) >= 1:
                    domain_cell = cols[0]
                    domain_link = domain_cell.find('a')
                    domain = domain_link.text.strip() if domain_link else domain_cell.text.strip()
                    if domain and '.' in domain:
                        domains.append(domain)
                        page_domains += 1

            print(f"{Fore.BLUE}  Halaman {page}: +{page_domains} domain{Style.RESET_ALL}")

            next_button = soup.find('a', string=lambda t: t and 'Next' in t)
            if not next_button:
                break

            time.sleep(2.5)

        if domains:
            print(f"{Fore.GREEN}  Total: {len(domains)} domain{Style.RESET_ALL}")
            return list(set(domains))
        else:
            return []

    except Exception as e:
        print(f"{Fore.RED}  Error: {str(e)}{Style.RESET_ALL}")
        return []

def main():
    print(f"{Fore.MAGENTA}{'-' * 60}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}Reverse IP Lookup (RapidDNS) by {WATERMARK}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}{'-' * 60}{Style.RESET_ALL}\n")

    # Tanya nama file input
    default_input = "ip.txt"
    input_file = input(f"{Fore.YELLOW}Masukkan nama file IP (default: {default_input}): {Style.RESET_ALL}").strip()
    if not input_file:
        input_file = default_input

    # Pastikan file ada
    if not os.path.isfile(input_file):
        print(f"{Fore.RED}File '{input_file}' tidak ditemukan!{Style.RESET_ALL}")
        return

    # Tanya nama file output
    default_output = "result.txt"
    output_file = input(f"{Fore.YELLOW}Masukkan nama file output (default: {default_output}): {Style.RESET_ALL}").strip()
    if not output_file:
        output_file = default_output

    # Baca daftar IP
    try:
        with open(input_file, 'r') as f:
            ip_list = [line.strip() for line in f if line.strip() and '.' in line.strip()]
        print(f"\n{Fore.BLUE}Total IP yang akan diproses: {len(ip_list)}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Gagal membaca file: {e}{Style.RESET_ALL}")
        return

    all_domains = []
    for idx, ip in enumerate(ip_list, 1):
        print(f"\n{Fore.CYAN}[{idx}/{len(ip_list)}] {ip}{Style.RESET_ALL}")
        domains = reverse_ip_lookup(ip)
        all_domains.extend(domains)
        time.sleep(1.2)

    # Simpan hasil
    unique_domains = list(set(all_domains))
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for domain in sorted(unique_domains):
                f.write(f"{domain}\n")
        print(f"\n{Fore.GREEN}Berhasil disimpan ke '{output_file}' ({len(unique_domains)} domain unik){Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Gagal menyimpan file: {e}{Style.RESET_ALL}")

    print(f"\n{Fore.MAGENTA}Selesai - Powered by {WATERMARK}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}{'-' * 60}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()