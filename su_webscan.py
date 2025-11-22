
#!/usr/bin/env python3
# SU-WebScan: Web Directory and File Scanner

import requests
import argparse
import sys
import os # <--- এই লাইনটি যুক্ত করা হয়েছে
import threading
from queue import Queue
from datetime import datetime

# --- TERMINAL COLOR CODES ---
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    ENDC = '\033[0m'

# Global variables for threading and results
q = Queue()
found_paths = []
lock = threading.Lock()

def print_banner():
    """Prints the SU-WebScan ASCII Art banner."""
    banner = f"""{Colors.BLUE}
      ███████╗██╗   ██╗ ██████╗ ███╗   ██╗██╗   ██╗ 
      ██╔════╝██║   ██║██╔═══██╗████╗  ██║██║   ██║ 
      ███████╗██║   ██║██║   ██║██╔██╗ ██║██║   ██║ 
      ╚════██║██║   ██║██║   ██║██║╚██╗██║██║   ██║ 
      ███████║╚██████╔╝╚██████╔╝██║ ╚████║╚██████╔╝ 
      ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝ {Colors.ENDC}
            {Colors.CYAN}S U - W E B S C A N | Web Directory Scanner v1.0{Colors.ENDC}
    """
    print(banner)

def get_status_color(status_code):
    """Returns color based on HTTP Status Code."""
    if 200 <= status_code < 300:
        return Colors.GREEN # Success (2xx)
    elif 300 <= status_code < 400:
        return Colors.BLUE  # Redirection (3xx)
    elif 400 <= status_code < 500:
        return Colors.YELLOW # Client Error (4xx, e.g., 403, 404)
    else:
        return Colors.RED # Server Error (5xx)

def scan_worker(target_url):
    """Worker function for multithreading directory lookups."""
    while not q.empty():
        path = q.get()
        full_url = f"{target_url}/{path}"
        
        # Ensure URL starts with http:// or https://
        if not full_url.startswith('http'):
            full_url = "http://" + full_url.lstrip('/') # Added lstrip to prevent double //
        else:
             full_url = full_url.replace('//', '/', 1).replace(':/', '://') # Clean up URL format

        try:
            # Send a HEAD request for speed, and fall back to GET if necessary
            # We explicitly ignore 404s in the printing logic below, but we check everything else.
            response = requests.head(full_url, timeout=5, allow_redirects=True)
            status_code = response.status_code
            
            # 404 is the expected "not found" response for a missing path.
            # We want to print everything EXCEPT 404.
            if status_code != 404: 
                color = get_status_color(status_code)
                output = f"{color}[{status_code}]{Colors.ENDC} - {full_url}"
                
                with lock:
                    print(output)
                    found_paths.append(output)

        except requests.exceptions.RequestException:
            # Ignore connection errors, timeouts, etc.
            pass

        q.task_done()

def start_scan(target_url, wordlist_path, num_threads):
    """Manages the multithreaded directory scanning process."""
    # Check if wordlist file exists using imported 'os'
    if not os.path.exists(wordlist_path):
        print(f"{Colors.RED}[FATAL] Wordlist Not Found:{Colors.ENDC} {wordlist_path}")
        sys.exit(1)

    print(f"\n{Colors.YELLOW}[*] Starting Directory Scan for: {target_url}{Colors.ENDC}")
    print(f"[*] Using wordlist: {wordlist_path}")
    print(f"[*] Threads: {num_threads}")
    
    # Load wordlist into Queue
    with open(wordlist_path, 'r') as f:
        paths = [line.strip() for line in f if line.strip()]

    for path in paths:
        q.put(path)

    # Start the worker threads
    for _ in range(num_threads):
        t = threading.Thread(target=scan_worker, args=(target_url,))
        t.daemon = True # Allows program to exit even if threads are running
        t.start()

    # Wait for the queue to be empty
    q.join()
    
    print(f"\n{Colors.YELLOW}[*] Directory scan finished.{Colors.ENDC}")


def main():
    print_banner()
    
    parser = argparse.ArgumentParser(
        description="SU-WebScan: A multithreaded web directory and file scanner.",
        usage=f"{sys.argv[0]} -u <target_url> -w <wordlist_path> [-t <threads>]"
    )
    parser.add_argument("-u", "--url", dest="url", help="Target URL (e.g., http://example.com)", required=True)
    parser.add_argument("-w", "--wordlist", dest="wordlist", help="Path to the directory/file wordlist.", required=True)
    parser.add_argument("-t", "--threads", dest="threads", help="Number of threads for faster scanning (Default: 20)", type=int, default=20)
    
    args = parser.parse_args()

    # 1. Run Scan
    t1 = datetime.now()
    start_scan(args.url, args.wordlist, args.threads)
    t2 = datetime.now()
    total_time = t2 - t1

    # 2. Display Final Summary
    print("\n" + "=" * 80)
    print(f"{Colors.GREEN}[SUCCESS] WebScan Summary ({len(found_paths)} potential paths found):{Colors.ENDC}")
    if found_paths:
        for path in sorted(found_paths):
            print(f"    - {path}")
    else:
        print(f"{Colors.RED}[-] No potential directories or files were found using the provided wordlist.{Colors.ENDC}")
        
    print(f"{Colors.YELLOW}[*] Total scan time: {total_time}{Colors.ENDC}")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.RED}[INTERRUPTED] Scan stopped by user.{Colors.ENDC}")
        sys.exit(0)

