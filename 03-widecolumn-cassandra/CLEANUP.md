# Cleanup — Cassandra

## Drop the keyspace
```bash
cqlsh -e "DROP KEYSPACE iot;"
```

## Stop the service

**macOS:** `brew services stop cassandra`
**WSL:**   `sudo service cassandra stop`

## Uninstall (optional)

**macOS:**
```bash
brew uninstall cassandra
brew uninstall openjdk@11        # only if you installed it just for this
rm -rf /opt/homebrew/var/lib/cassandra /opt/homebrew/var/log/cassandra
```

**WSL:**
```bash
sudo apt purge -y cassandra
sudo rm -rf /var/lib/cassandra /var/log/cassandra
```

## Remove the Python virtual env
```bash
deactivate 2>/dev/null
rm -rf .venv
```
