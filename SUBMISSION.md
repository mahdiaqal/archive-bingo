# ArchiveBingo — Cooperative Evidence-Matching Game

**Contribution type**

Builder → Intelligent Contracts

## Description

ArchiveBingo is a cooperative three-by-three game. Players cite numbered passages from a pinned archive to mark squares describing completed events. Accepted plays fill the shared board, credit the claimant and form rows, columns, and diagonals.

The leader and validators independently retrieve the full archive and verify its SHA-256. Each runs a GenLayer language-model judgment over every selected criterion and passage. Validators compare the exact source text and the ordered vector of `SUPPORTED`, `UNSUPPORTED`, and `UNKNOWN` decisions. The game applies an entire move only when every pair is supported. This makes interpretation consequential to both the board and who completes its first line.

The archive fixture contains fictional field notes. One passage describes a planned bicycle repair and another describes a completed repair. Only the completed repair establishes the square's criterion. A public view exposes each marked square's criterion, passage, and claimant.
