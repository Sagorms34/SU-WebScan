
# 🌐 SU-WebScan: Web Directory and File Scanner

SU-WebScan is a fast and efficient tool built in Python for scanning web servers to find potential hidden directories and files. It uses a multithreaded approach with a customizable wordlist to fuzz for common or interesting paths, making it a valuable tool for web application security analysis.

## ✨ Features

* **Multithreaded Fuzzing:** Uses parallel threads to rapidly check multiple paths, ensuring a quick scan time.
* **HTTP Status Code Analysis:** Clearly displays the HTTP status code (e.g., 200, 403) for each potential path, helping identify valid directories and restricted areas.
* **Target Flexibility:** Works with any standard URL (with permission), including local setups like `http://127.0.0.1`.
* **Clean Output:** Colored output helps easily distinguish between successful finds (2xx), redirects (3xx), and client errors (4xx).

## ⚙️ Installation

### Prerequisites

You need **Python 3** installed on your system.

### Steps

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/Sagorms34/SU-WebScan.git](https://github.com/Sagorms34/SU-WebScan.git)
    cd SU-WebScan
    ```

2.  **Install Requirements:**
    The tool requires the `requests` library.
    ```bash
    pip install requests
    ```

3.  **Create Wordlist:**
    Create a file named `dir_wordlist.txt` containing directory and file names to check (one path per line).
    ```bash
    nano dir_wordlist.txt
    # Inside the file, add paths like: admin, backup, test, config, robots.txt, etc.
    ```

## 🚀 Usage

The tool requires a target URL (`-u`) and a wordlist file (`-w`). The number of threads (`-t`) is optional (default is 20).

| Task | Command | Description |
| :--- | :--- | :--- |
| **Standard Scan** | `python3 su_webscan.py -u http://example.com -w dir_wordlist.txt` | Scans using 20 default threads. |
| **Fast Scan** | `python3 su_webscan.py -u http://target.com -w dir_wordlist.txt -t 50` | Uses 50 threads for much faster path discovery. |
| **Show Help** | `python3 su_webscan.py -h` | Displays all arguments and options. |

### 💻 Example Output (Localhost Scan)

```bash
$ python3 su_webscan.py -u [http://127.0.0.1](http://127.0.0.1) -w dir_wordlist.txt -t 30 

      ... (SU-WebScan Banner) ...
            S U - W E B S C A N | Web Directory Scanner v1.0
    
[*] Starting Directory Scan for: [http://127.0.0.1](http://127.0.0.1)
[*] Using wordlist: dir_wordlist.txt
[*] Threads: 30
[200] - [http://127.0.0.1/admin](http://127.0.0.1/admin)
[200] - [http://127.0.0.1/backup](http://127.0.0.1/backup)
[200] - [http://127.0.0.1/index.php](http://127.0.0.1/index.php)
...

[SUCCESS] WebScan Summary (3 potential paths found):
    - [200] - [http://127.0.0.1/admin](http://127.0.0.1/admin)
    - [200] - [http://127.0.0.1/backup](http://127.0.0.1/backup)
    - [200] - [http://127.0.0.1/index.php](http://127.0.0.1/index.php)
[*] Total scan time: 0:00:00.015924
================================================================================

