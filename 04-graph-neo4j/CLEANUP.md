# Cleanup — Neo4j

## Wipe the graph
```bash
cypher-shell -u neo4j -p tutorial123 "MATCH (n) DETACH DELETE n"
```

## Stop the service

**macOS:** `brew services stop neo4j`
**WSL:**   `sudo service neo4j stop`

## Uninstall (optional)

**macOS:**
```bash
brew uninstall neo4j
rm -rf /opt/homebrew/var/neo4j
```

**WSL:**
```bash
sudo apt purge -y neo4j
sudo rm -rf /var/lib/neo4j /var/log/neo4j
```

## Remove the Python virtual env
```bash
deactivate 2>/dev/null
rm -rf .venv
```
