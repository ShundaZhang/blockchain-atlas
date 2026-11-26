# -*- coding: utf-8 -*-
"""Bilingual introduction, reviewed against the public pq-coin repository."""
from common import pick, href, section, cards, table, callout
REPO='https://github.com/ShundaZhang/pq-coin'
REVIEW_COMMIT='c6757512c3c2463c9baa32ef4810d60b2bedd2ef'

def project_overview(lang):
    t=lambda en,zh:pick(lang,en,zh)
    body='<p>'+t('My educational blockchain project connects post-quantum transaction authorization with a small, inspectable ledger: ML-DSA-44 signatures, SHA-256 proof of work, local PQ transfers and escrow examples.','我的教学型区块链项目，将抗量子交易授权放进可以逐项检查的小型账本：ML-DSA-44 签名、SHA-256 工作量证明、本地 PQ 转账及托管示例。')+'</p>'
    body+='<p>'+t('PQ is the local chain’s native test coin, not an Ethereum token or a public production network.','PQ 是本地链的原生测试币，不是以太坊代币，也不是公开生产网络。')+'</p>'
    body+='<div class="hero-actions"><a class="button" href="'+href('practice',lang,'pq-coin')+'">'+t('Explore the project','阅读项目介绍')+'</a><a class="text-link" href="'+REPO+'" target="_blank" rel="noopener noreferrer">GitHub · pq-coin</a></div>'
    return section('MY PROJECT / POST-QUANTUM',t('pq-coin · A post-quantum learning chain','pq-coin · 抗量子教学链'),t('A personal project alongside the atlas’s Solidity exercises.','与本站 Solidity 练习并列的个人项目。'),body,'pq-coin')

def project_pointer(lang):
    t=lambda en,zh:pick(lang,en,zh)
    return callout(t('From signature concepts to my pq-coin project','从签名概念到我的 pq-coin 项目'),t('pq-coin uses ML-DSA-44 to authorize local transactions and sign blocks; SHA-256 PoW has a separate role in the ledger. This is a concrete study example, not a claim that a post-quantum signature alone makes an entire network secure. ','pq-coin 用 ML-DSA-44 授权本地交易并签署区块；SHA-256 PoW 在账本中承担不同职责。这是具体学习案例，并不意味着仅换用抗量子签名就能保证整个网络安全。 ')+'<a href="'+href('practice',lang,'pq-coin')+'">'+t('Read the architecture and source links','查看架构与源码入口')+'</a> · <a href="'+REPO+'" target="_blank" rel="noopener noreferrer">GitHub</a>')

def project_section(lang):
    t=lambda en,zh:pick(lang,en,zh)
    body='<p>'+t('pq-coin (PQ币 / PQ) is my Python-based educational blockchain. Its v0.2 design uses OpenSSL ML-DSA-44 for transaction and block signatures and SHA-256 proof of work for mining. The local native test coin has a fixed genesis issuance of 1,000,000 PQ with no further issuance.','pq-coin（PQ币 / PQ）是我用 Python 实现的教学型区块链。v0.2 设计通过 OpenSSL ML-DSA-44 对交易与区块签名，挖矿使用 SHA-256 工作量证明。本地原生测试币在创世时固定发行 1,000,000 PQ，之后不增发。')+'</p>'
    body+=cards([
        ('LOCAL CHAIN',t('Follow authorization into state changes','跟踪授权如何改变账本状态'),t('Read signed transfers, signature verification, balances, fees and local escrow transitions in pqc_v2.py.','在 pqc_v2.py 中阅读签名转账、签名验证、余额、手续费与本地托管状态转换。')),
        ('EVM CHECKPOINT',t('Commit a block hash, not a proof of the whole chain','记录区块哈希，不等于验证整条链'),t('PqcCheckpoint records publisher-submitted local block checkpoints. The EVM contract does not execute the local PoW or verify ML-DSA signatures.','PqcCheckpoint 记录发布者提交的本地区块检查点；EVM 合约不执行本地 PoW，也不验证 ML-DSA 签名。')),
        ('EVM ESCROW',t('A separate test-ETH exercise','独立的测试 ETH 练习'),t('TimedHashlockEscrow illustrates claim and timeout-refund flows for test ETH. It does not mint PQ or bridge local PQ balances.','TimedHashlockEscrow 展示测试 ETH 的领取与超时退款；它不铸造 PQ，也不跨链转移本地 PQ 余额。')),
    ])
    body+=table([t('Layer','层次'),t('What to inspect','观察什么'),t('Source','源码入口')],[
        (t('Local chain','本地链'),t('ML-DSA-44 signing / verification, replay and local state rules','ML-DSA-44 签名 / 验证、重放及本地状态规则'),'<a href="'+REPO+'/blob/main/pqc_v2.py" target="_blank" rel="noopener noreferrer">pqc_v2.py</a> · <a href="'+REPO+'/blob/main/test_pqc_v2.py" target="_blank" rel="noopener noreferrer">test_pqc_v2.py</a>'),
        (t('Local EVM','本地 EVM'),t('Checkpoint publication and independent escrow behavior on a development EVM','开发 EVM 上的检查点发布和独立托管行为'),'<a href="'+REPO+'/tree/main/evm" target="_blank" rel="noopener noreferrer">evm/</a> · <a href="'+REPO+'/blob/main/check_evm.sh" target="_blank" rel="noopener noreferrer">check_evm.sh</a>'),
        (t('Optional Sepolia path','可选 Sepolia 路径'),t('Deployment checklist, contract reads and evidence; not an existing production deployment','部署清单、合约读值与证据，不是已上线生产部署'),'<a href="'+REPO+'/blob/main/docs/SEPOLIA.md" target="_blank" rel="noopener noreferrer">docs/SEPOLIA.md</a>'),
    ])
    body+='<h3>'+t('Suggested reading path','建议阅读顺序')+'</h3><p>'+t('Start with the README and local guide, follow the signed message and verification path, then read the tests and the separate EVM examples. The repository provides demo.sh, test_pqc_v2.py and check_evm.sh; follow its environment requirements rather than treating these links as a one-click deployment.','先读 README 与本地指南，再跟踪签名消息和验证路径，然后阅读测试及独立的 EVM 示例。仓库提供 demo.sh、test_pqc_v2.py、check_evm.sh；运行时应遵循仓库环境要求，不应把这些入口当作一键公开部署。')+'</p>'
    body+='<p class="references"><a href="'+REPO+'" target="_blank" rel="noopener noreferrer">'+t('Project repository','项目仓库')+'</a> · <a href="'+REPO+'/blob/main/docs/LOCAL.md" target="_blank" rel="noopener noreferrer">'+t('Local guide','本地指南')+'</a> · <a href="'+REPO+'/blob/main/docs/SEPOLIA.md" target="_blank" rel="noopener noreferrer">'+t('Sepolia guide','Sepolia 指南')+'</a></p>'
    body+=callout(t('Experimental scope and deployment status','实验范围与部署状态'),t('This is not a public P2P mainnet or an audited asset-custody product. The reviewed README states that the Sepolia contracts have not yet been broadcast. Checkpoint publication does not make Ethereum validate the local chain, and the test-ETH escrow is not a trustless PQ bridge. Do not use real assets or upload temporary wallet PEM files.','这不是公开 P2P 主网，也不是经过审计的资产保管产品。所核对 README 明确说明尚未广播 Sepolia 合约。发布检查点不代表以太坊验证了本地链，测试 ETH 托管也不是无需信任的 PQ 跨链桥。不要使用真实资产或上传临时钱包 PEM 文件。'))
    body+='<p class="references">'+t('Project information reviewed 26 Nov 2026 against the README, documentation and selected source at ','项目信息于 2026 年 11 月 26 日对照 README、文档及部分源码核验，版本为 ')+'<a href="'+REPO+'/commit/'+REVIEW_COMMIT+'" target="_blank" rel="noopener noreferrer">'+REVIEW_COMMIT[:8]+'</a>'+t('. This website update did not rerun the project or deploy contracts.','。本次网站更新未重新运行该项目，也未部署合约。')+'</p>'
    return section('PERSONAL PROJECT / PQC × BLOCKCHAIN',t('pq-coin · My post-quantum blockchain experiment','pq-coin · 我的抗量子区块链实验'),t('Connect signatures, state validation, PoW and explicit cross-system trust boundaries.','把签名、状态验证、PoW 与跨系统信任边界放在同一个工程案例中理解。'),body,'pq-coin')
