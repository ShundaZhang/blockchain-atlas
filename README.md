# Blockchain & Crypto Atlas

**Live:** https://shundazhang.github.io/blockchain-atlas/

Independent bilingual learning website, default English, with an EN / 中文 switch linked to the equivalent chapter. Shared language preference across the personal-home atlases.

## Coverage

- Blockchain state machines, history, cryptography and consensus
- Bitcoin, Ethereum, transactions, wallets and gas
- Decentralized money, monetary authority, censorship resistance, Web3, ownership and DAO governance
- Solidity, smart contracts and a complete fixed-supply ERC-20 issuance example
- Stablecoins including USD₮ / USDT, reserves, issuer powers and cross-chain identity
- DeFi AMMs/lending, oracles, applications and security
- One integrated Scaling & Cross-chain chapter: Ethereum L2/fault and validity proofs, blobs/PeerDAS, implementation paths, Bitcoin Lightning channels/HTLCs/liquidity/recovery and a local Polar regtest guide
- Bridges, cross-chain intents, ERC-4337/EIP-7702 smart wallets, BOLT 12/splicing and Taproot Assets, with a dated deployed-versus-planned Web3 snapshot
- 32 original bilingual diagram placements, 3 local browser labs and 2 runnable contract examples
- Source-linked lessons and a searchable primary-resource directory

No live prices, wallet connection, token sale or real-fund transaction is included. Browser labs do not upload or persist exercise inputs; only the selected language is stored locally. The hash lab is a SHA-256 teaching model, not Bitcoin/Ethereum consensus. The AMM lab is a floating-point v2-style illustration.

## Build and verify

Python standard library:

```sh
python3 -B build.py
python3 -B audit.py
python3 -B check-foundations.py
node check-labs.cjs
python3 -m http.server 8771
```

`build.py` generates both languages and a deterministic `examples.zip` from the pinned source/lockfile. Generated documents and downloads are committed; GitHub Pages publishes `main` at `/` without a server-side build.

The [runnable project](examples/README.md) compiles using solc 0.8.30 and executes on a loopback Hardhat chain 31337. Read its instructions for actual EVM tests, demo output and the separate Remix VM path. Development dependencies are ignored in Git and excluded from the downloadable ZIP.

## Source review

Reviewed **1 October 2026**. Protocol rules, product interfaces, issuer support and testnets can change. Compiler/library versions are pinned for reproducibility and are not claimed to be the latest. A working link does not guarantee access from all networks or accounts.

Content, diagrams, browser models and example contracts are original. OpenZeppelin is imported as an upstream MIT-licensed dependency; its source is not mirrored into the atlas. Educational examples are not a financial product, audited production protocol or recommendation to buy an asset.

## Personal project: pq-coin

The overview links to a bilingual project introduction in `practice.html#pq-coin`; the cryptography chapter and searchable resource directory also link to [ShundaZhang/pq-coin](https://github.com/ShundaZhang/pq-coin). `pq_coin_project.py` keeps the introduction and the reviewed public source commit together. Project information was checked on 26 November 2026; this does not re-date all protocol lessons. The atlas distinguishes local ML-DSA-44 / PoW ledger behavior from independent EVM checkpoint and test-ETH escrow examples. No project execution, asset transfer or contract deployment was performed for this site update.


## Foundations expansion · 30 November 2026

`foundations_content.py` and `foundations_diagrams.py` add chain/Merkle structure,
inclusion proofs, transaction submission and state changes, tamper-resistance
boundaries, and the historical Fabric DataHash encoding case. Six new diagram
designs are placed in Foundations; the L1/L2 diagram and definitions are also
reused at `scaling.html#l1-l2` (both languages). The prior scaling chapter already
covered rollups/channels, but lacked a focused L1/L2 definition and comparison.

The Fabric implementation is pinned to
`33c97944e427ef2bd7314c61d5a87e0880999d38`. The chapter distinguishes a flat hash
from a Merkle tree and describes CVE-2023-46132 as a historical, patched encoding
issue, not a SHA-256 collision. Domain-separated four-leaf teaching hashes are
not represented as Bitcoin consensus. `check-foundations.py` exercises proofs,
modified data, sibling ordering and count/length framing, without a node or
financial transaction. This targeted review does not re-date all other lessons.


## Plain-language primer and equations · 30 November 2026

`foundations.html#quickstart` (and its Chinese equivalent) now starts with the
shared-ledger explanation, a simple chain, a transfer flow and before/after
balances. `primer_content.py` and `primer_diagrams.py` keep the bilingual lesson
and four original diagrams together. `primer_math.py` renders native MathML
with local overflow regions: toy chain hashing, state transition, append-only
normal extension, balances, signing/verification, file anchoring, header/Merkle
commitments, tamper linkage and Fabric DataHash. Each formula states its scope;
the teaching hash chain is not presented as Bitcoin/Ethereum serialization.
No external math renderer or CDN is needed. The first formula’s last digest
is fixed-width; variable structured inputs still need unambiguous encoding.

## Scaling terminology · 30 November 2026

The opening of `scaling.html#l1-l2` now presents nine explicit definitions before
the technical diagram: L1, L2, rollup, payment channel, Lightning Network,
sidechain, validium, cross-chain bridge and data availability. `scaling_terms.py`
keeps the bilingual text together. Each definition has its own stable anchor;
`#lightning-definition` is distinct from the existing `#lightning` implementation
section. BOLT #0 was added to the primary-resource directory. The existing short
L1/L2 comparison in Foundations is retained rather than duplicating the full
glossary. The atlas uses a security-derived L2 definition, includes channels,
and does not equate every fast bridged chain with a rollup.
