# Cleanup — Redis

## Remove the tutorial keys

```bash
redis-cli DEL leaderboard
redis-cli --scan --pattern 'session:*' | xargs -r redis-cli DEL
```

Or wipe the whole DB (tutorial-only machines):

```bash
redis-cli FLUSHDB
```

## Stop the service

**macOS:** `brew services stop redis`
**WSL:** `sudo service redis-server stop`

## Uninstall (optional)

**macOS:** `brew uninstall redis`
**WSL:** `sudo apt purge -y redis-server`

## Remove the Python virtual env

```bash
deactivate 2>/dev/null
rm -rf .venv
```
