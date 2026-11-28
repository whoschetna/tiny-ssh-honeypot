
# SSH Honeypot Lab

A hands-on cybersecurity project exploring SSH honeypots, login-attempt logging, and basic log analysis using Python.

This project uses [tiny-ssh-honeypot](https://github.com/sjinks/tiny-ssh-honeypot), an open-source SSH honeypot written in C by Volodymyr Kolesnykov.

I extended the project with a Python log analyser, performed local SSH login tests, and documented the results.

## What is an SSH Honeypot?

An SSH honeypot is a decoy SSH service designed to receive connection attempts and record activity such as attempted usernames and connection details.

It can help security learners understand how suspicious login activity is observed and analysed.

## My Contributions

- Set up and built the original C-based SSH honeypot using CMake.
- Configured it to listen on localhost port 2222.
- Tested SSH connections using an SSH client.
- Added password redaction to the logging pipeline.
- Developed a Python log analyser using regular expressions and Counter.
- Created a sanitised sample log for testing.

## Features

### SSH Honeypot
- Receives SSH connections.
- Records attempted usernames.
- Logs connection activity.

### Python Log Analyser
- Counts incoming connections.
- Counts login attempts.
- Identifies unique usernames.
- Identifies unique source IP addresses.
- Reports protocol errors.
- Displays the most frequently targeted usernames.

## Project Structure

    tiny-ssh-honeypot/
    ├── src/                 # Original C honeypot source
    ├── tools/
    │   └── analyze_logs.py  # Python log analyser
    ├── samples/
    │   └── sample.log       # Sanitised sample log
    ├── logs/                # Local logs (not committed)
    ├── build/               # Build files (not committed)
    ├── .gitignore
    ├── CMakeLists.txt
    ├── LICENSE
    └── README.md

## Requirements

- Linux or WSL Ubuntu
- GCC
- CMake
- Git
- Python 3
- libev development library

## Build Instructions

Clone the repository:

    git clone <your-repository-url>
    cd <your-repository-name>

Install dependencies on Ubuntu:

    sudo apt update
    sudo apt install build-essential cmake git libev-dev pkg-config

Configure and build:

    cmake -S . -B build
    cmake --build build -j2

## Run the Honeypot

For safe local testing, bind the honeypot to localhost:

    ./build/tiny-ssh-honeypot --address 127.0.0.1 --port 2222

In another terminal, connect using:

    ssh -p 2222 -o PreferredAuthentications=password -o PubkeyAuthentication=no -o NumberOfPasswordPrompts=1 demo_user@127.0.0.1

Use only dummy credentials.

## Analyse Logs

Analyse the included sample:

    python3 tools/analyze_logs.py samples/sample.log

Analyse your local log:

    python3 tools/analyze_logs.py logs/honeypot.log

## Sample Output

    ===== SSH HONEYPOT REPORT =====
    Incoming connections: 2
    Login attempts:       1
    Protocol errors:      1
    Unique usernames:     1
    Unique source IPs:    1

    Most targeted usernames:
      admin: 1

    Source IP activity:
      127.0.0.1: 1

These figures represent local demonstration data, not real-world attack statistics.

## Safety Notes

- The honeypot is intended for controlled learning and testing.
- Bind to 127.0.0.1 for local experiments.
- Do not expose the service to the public internet.
- Use dummy credentials only.
- Never publish raw logs containing passwords or other sensitive information.

## Credits and Licence

The underlying honeypot was created by Volodymyr Kolesnykov:

https://github.com/sjinks/tiny-ssh-honeypot

The original project is distributed under the MIT License. Its original licence and copyright notices are retained.

The Python log analyser and additional documentation in this lab are my contributions.
