# ArchiveBingo

ArchiveBingo is a cooperative GenLayer game. Players fill a shared three-by-three board by matching passages from a published archive to events described on the squares. The first player to complete a line is recorded and players can continue filling the remaining squares.

Deploy with a commit-pinned GitHub JSON path and the SHA-256 of its bytes. The document supplies nine square criteria and nine to sixteen distinct passages. The bundled fixture contains fictional field notes. Squares and passages use zero-based indexes.

Call `play(submission)` with a JSON string containing one to three `[square, passage]` pairs. Each validator independently fetches the entire archive, checks the expected digest, and asks its model to evaluate the selected passage against the exact criterion. The validator compares the source text and the complete ordered verdict vector. A confirmed `UNSUPPORTED` or `UNKNOWN` rejects the whole move. A batch of confirmed `SUPPORTED` decisions marks all its squares.

Each square has one claimant and each passage can fill one square. `get_board()` returns the bitmask, marked squares with their source passages and player addresses, completed lines, and the first player to complete a line. Results evaluate relationships within the published game archive.

```sh
pip install -r requirements-dev.txt
genvm-lint check contracts/ArchiveBingo.py
python -m pytest tests -q
```

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
