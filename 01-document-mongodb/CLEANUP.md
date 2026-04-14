# Cleanup — MongoDB

## Drop the tutorial data

```bash
mongosh --eval 'db.getSiblingDB("blog").dropDatabase()'
```

## Stop the service

**macOS:**
```bash
brew services stop mongodb-community@7.0
```

**WSL:**
```bash
pkill mongod
```

## Uninstall (optional)

**macOS:**
```bash
brew uninstall mongodb-community@7.0
brew untap mongodb/brew
rm -rf /opt/homebrew/var/mongodb
```

**WSL:**
```bash
sudo apt purge -y mongodb-org*
sudo rm -rf /var/log/mongodb /var/lib/mongodb /data/db
```

## Remove the Python virtual env

From this tutorial folder:
```bash
deactivate 2>/dev/null
rm -rf .venv
```
