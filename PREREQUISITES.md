# Prerequisites

Every tutorial assumes the following. Set these up **once**, then use them across
all four tutorials.

## 1. Operating system

Supported:

- **macOS 12+** with [Homebrew](https://brew.sh).
- **Windows 10/11** with **WSL 2** running **Ubuntu 22.04+**.

To install WSL + Ubuntu on Windows (PowerShell as Administrator):

```powershell
wsl --install -d Ubuntu
```

All tutorial commands that say "terminal" mean the macOS Terminal app or the
Ubuntu WSL shell.

## 2. Homebrew (macOS only)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Verify: `brew --version`

## 3. apt (WSL only) — update first

```bash
sudo apt update && sudo apt upgrade -y
```

## 4. Python 3.10+ and pip

**macOS:**
```bash
brew install python@3.11
```

**WSL Ubuntu:**
```bash
sudo apt install -y python3 python3-pip python3-venv
```

> `python3-venv` is easy to miss — install it even if `python3` is already
> present, otherwise `python3 -m venv .venv` will fail with
> *"ensurepip is not available"*.

Verify:
```bash
python3 --version    # expect 3.10 or newer
pip3 --version
```

## 5. Git (optional but recommended)

**macOS:** `brew install git`
**WSL:** `sudo apt install -y git`

## 6. Editor

Any editor is fine (VS Code, nano, vim). VS Code has good WSL integration.

## 7. Per-tutorial virtual environment

Each tutorial folder has its own `requirements.txt`. The recommended workflow
inside any tutorial folder is:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

When finished, `deactivate` returns you to the system shell.

## 8. Resource note about Cassandra

Tutorial 3 (Cassandra) runs on the JVM and needs **≥ 1 GB free RAM**. Close
browser tabs and heavy apps before starting it. If your laptop has only 4 GB
total RAM, complete the other three tutorials first and do Cassandra last.

## 9. Terminal basics you should know

- `cd <folder>`, `ls`, `pwd`
- editing a file with `nano <file>` or your editor of choice
- stopping a running process with `Ctrl+C`
- starting and stopping system services (`brew services …` on macOS, `sudo service …` on WSL — note WSL 2 uses SysV-style `service`, not `systemctl`, unless you have enabled systemd)

That's everything. Pick a tutorial folder and start.
