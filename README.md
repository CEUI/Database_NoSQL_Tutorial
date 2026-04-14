# NoSQL Hands-On Tutorials

Four standalone tutorials that introduce the four major NoSQL database families to
undergraduate students who already know basic SQL. Each tutorial is self-contained
(~2–3 hours), runs natively on **macOS** (Homebrew) or **Windows WSL Ubuntu** (apt),
and uses only free/open-source software.

## The four tutorials

| # | Family | Database | Folder |
|---|---|---|---|
| 1 | Document | MongoDB Community | [`01-document-mongodb/`](01-document-mongodb/) |
| 2 | Key-Value | Redis | [`02-keyvalue-redis/`](02-keyvalue-redis/) |
| 3 | Wide-Column | Apache Cassandra | [`03-widecolumn-cassandra/`](03-widecolumn-cassandra/) |
| 4 | Graph | Neo4j Community | [`04-graph-neo4j/`](04-graph-neo4j/) |

Suggested order: top-to-bottom, in increasing conceptual distance from SQL —
but every tutorial stands on its own, so you can pick any one.

## Before you start

Read [`PREREQUISITES.md`](PREREQUISITES.md) once. It covers Python, pip, and the
package managers (`brew` / `apt`) that every tutorial assumes.

## Structure of each tutorial folder

```
NN-family-dbname/
├── README.md        full walkthrough
├── dataset/
│   └── generate.py  seeded data generator (~1000 records)
├── scripts/         Python driver examples
├── requirements.txt Python dependencies
├── exercises.md     student tasks
├── SOLUTIONS.md     instructor answer key
└── CLEANUP.md       stop the service and uninstall
```

## What students learn

Each tutorial teaches one NoSQL family's **signature data model and query
pattern** and ends with a written reflection: *"How would you model and query
this in SQL? What is easier, what is harder, and why?"*

## Author

**netlabcode** — tutorial content and accompanying Python scripts.

## License

Tutorial content: CC-BY-4.0. Scripts: MIT. © netlabcode.
