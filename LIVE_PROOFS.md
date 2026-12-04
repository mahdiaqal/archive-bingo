# StudioNet verification

- [Deployed contract](https://explorer-studio.genlayer.com/address/0xac13F7b6a3f50F53368fa968FD2cF54F04b805CE)
- [Deployed source](https://github.com/mahdiaqal/archive-bingo/blob/bd2f8474d51c9aa0dc40d3f323f92d44d929ed3b/contracts/ArchiveBingo.py)
- [Exact archive fixture](https://github.com/mahdiaqal/archive-bingo/blob/bd2f8474d51c9aa0dc40d3f323f92d44d929ed3b/fixtures/field-notes.json)
- [Machine-readable receipts and board snapshot](PROOFS.json)

StudioNet finalized the deployment and three moves with successful execution and validator majority agreement. The deployed source matched the published source.

| Operation | StudioNet transaction | Verified outcome |
| --- | --- | --- |
+| deploy | [Receipt](https://explorer-studio.genlayer.com/transactions/0x52ec4eb0aa4aebea3cb1312aee3bded795e38f88fe1119b7178a4d26588b2c98) | Deployed source matched |
| mixed-play | [Receipt](https://explorer-studio.genlayer.com/transactions/0xe46b3d80072591cdc183d9e6d96438d35564aafd9103cd99477514ee49d5a9c0) | Rejected with \`UNSUPPORTED\`, \`SUPPORTED\`. Board mask stayed zero. |
| open-row | [Receipt](https://explorer-studio.genlayer.com/transactions/0x4316f95a66ccf42ae760d579870d750dd7fa369d64faa8fc5220c1b5096404fb) | Marked squares 0 and 1 |
| finish-row | [Receipt](https://explorer-studio.genlayer.com/transactions/0x8c806d8c4f3f3b86ddf5f6baa60a9f00598a7c7ca5985fa3760572e3eda811f2) | A second wallet marked square 2 and completed line \`[0, 1, 2]\` |

The board credited the first two squares to the opening wallet and the closing square and first bingo to the second wallet. Each marked square exposed its criterion and exact passage.

Run `npm ci` and `node scripts/live.mjs --verify-only` to recheck the receipts and the three recorded claims. The public board remains playable after the first bingo.
