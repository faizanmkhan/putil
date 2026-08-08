# snapshot

A command-line system monitoring tool that takes periodic snapshots of CPU, memory, swap, and process statistics and writes them to a JSON file and stdout.

---

## Requirements

- Python 3.8+
- pip

---

## Installation

Clone the repository and install the package using pip:

```bash
git clone https://gitlab.com/faizanmkhan1/epm-practice-lab-python-tasks.git snapshot
cd snapshot
git checkout snapshot-util
pip install -U .
```

## Usage

Once installed, run the tool from anywhere using the `snapshot` command:

```bash
snapshot
```

This will run with default settings: 20 snapshots taken every 30 seconds, saved to `snapshot.json`.

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `-i` | Interval between snapshots in seconds | `30` |
| `-n` | Number of snapshots to take | `20` |
| `-f` | Output file name | `snapshot.json` |

### Examples

Take 5 snapshots every 10 seconds, saved to `output.json`:

```bash
snapshot -i 10 -n 5 -f output.json
```

Take a single snapshot immediately:

```bash
snapshot -i 1 -n 1
```

---

## Output format

Each snapshot is written as a single JSON object on its own line in the output file. Example:

```json
{
  "Tasks": {"total": 440, "running": 1, "sleeping": 354, "stopped": 1, "zombie": 0},
  "%CPU": {"user": 14.4, "system": 2.2, "idle": 82.7},
  "KiB Mem": {"total": 16280636, "free": 335140, "used": 11621308},
  "KiB Swap": {"total": 16280636, "free": 335140, "used": 11621308},
  "Timestamp": 1624400255
}
```

| Field | Description |
|-------|-------------|
| `Tasks` | Total process count broken down by state (running, sleeping, stopped, zombie) |
| `%CPU` | CPU time split between user processes, system/kernel, and idle |
| `KiB Mem` | Physical RAM usage in kibibytes |
| `KiB Swap` | Swap/virtual memory usage in kibibytes |
| `Timestamp` | Unix timestamp of when the snapshot was taken |

The output file is cleared every time the script starts. Each new run overwrites the previous file.

---

## Project structure

```
snapshot/
├── snapshot/
│   |── __init__.py
│   │── snapshot.py
├── README.md
├── requirements.txt
├── setup.py
```
