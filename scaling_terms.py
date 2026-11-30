"""Focused bilingual glossary: protocol roles, not product marketing labels."""

def definitions(lang):
    t=lambda en,zh:zh if lang=='zh' else en
    entries=[
    ('layer-1','Layer 1 / L1','Layer 1 / L1（第一层）',
     'The base blockchain whose own protocol and consensus determine valid blocks, ordered history and state transitions. Bitcoin and Ethereum mainnet are L1 examples. L1 is a protocol role, not a synonym for “slow chain”; execution and consensus clients are components within Ethereum L1.',
     '具有自身协议及共识、确定有效区块、有序历史与状态转换的基础区块链，例如 Bitcoin、Ethereum 主网。L1 描述协议角色，不是“慢链”的同义词；Ethereum 执行客户端与共识客户端都属于 L1 内部组件。'),
    ('layer-2','Layer 2 / L2','Layer 2 / L2（第二层）',
     'A scaling protocol or system that performs some execution or repeated state updates off L1, while deriving specified security guarantees from L1-enforced validity, dispute or settlement rules. It need not be a separate blockchain. Here the term is security-based: inspect data availability, exits and control powers rather than accepting a label.',
     '把部分执行或高频状态更新放到 L1 之外，并通过 L1 可强制执行的有效性、争议或结算规则获得特定安全保障的扩容协议 / 系统。L2 不一定是一条独立区块链。本站按安全来源定义，仍需检查数据可用性、退出路径及控制权限。'),
    ('rollup-definition','Rollup','Rollup（汇总扩容）',
     'A type of L2 with off-L1 execution and L1 publication of the data needed to reconstruct state, plus commitments governed by fault-proof or validity-proof rules. Posting a hash alone is not a rollup. A sequencer acknowledgement is not the same milestone as L1 finality or withdrawal eligibility.',
     '一种 L2：在 L1 外执行，向 L1 发布重建状态所需的数据，并按欺诈 / 故障证明或有效性证明规则处理状态承诺。仅上传一个哈希不构成 Rollup；排序器确认不等于 L1 最终性或已经可提款。'),
    ('payment-channel-definition','Payment channel','Payment channel（支付通道）',
     'An arrangement in which participants lock funds under on-chain spending rules and exchange signed off-chain updates to their enforceable balance allocation. Opening/funding and closing/dispute paths use the base chain; each ordinary update need not be broadcast there. A channel is not itself a new blockchain.',
     '参与者按链上花费规则锁定资金，在链下交换签名更新，以改变可执行余额分配的机制。建通道 / 注资及关闭 / 争议路径使用底层链，普通更新无需逐笔广播上链。单个通道本身不是一条新区块链。'),
    ('lightning-definition','Lightning Network','Lightning Network（闪电网络）',
     'Bitcoin’s L2 payment-channel protocol and network. It connects channels so a payment can traverse multiple hops without a direct channel between sender and recipient. It is not another globally agreed blockchain, and BTC payments do not require issuing a new native coin. Bitcoin enforces the on-chain settlement paths; liquidity and monitoring remain necessary.',
     '基于 Bitcoin 的 L2 支付通道协议与网络。它连接多个通道，使付款方与收款方没有直接通道时也可多跳支付。它不是另一条拥有全网统一账本的区块链，BTC 支付不要求另发原生币；Bitcoin 执行链上结算路径，仍需流动性及必要监控。'),
    ('sidechain-definition','Sidechain','Sidechain（侧链）',
     'A separate blockchain with its own consensus, commonly connected to another chain by a bridge. Its execution correctness is not automatically enforced by the other chain. EVM compatibility or an Ethereum bridge does not by itself make a chain an Ethereum L2.',
     '具有自身共识、通常通过桥与另一条链连接的独立区块链。其执行正确性不自动由另一条链强制验证；EVM 兼容或接入 Ethereum 桥，本身都不能证明它是 Ethereum L2。'),
    ('validium-definition','Validium','Validium',
     'Off-L1 execution with validity proofs checked on the settlement chain, but execution data is kept outside that chain. It therefore adds external data-availability assumptions and is not equivalent to a rollup; a valid proof alone does not guarantee users can reconstruct state or exit.',
     '在结算链外执行，由结算链验证有效性证明，但执行数据保存在结算链之外。因此增加外部数据可用性假设，不能等同于 Rollup；证明有效也不单独保证用户能够重建状态或退出。'),
    ('bridge-definition','Cross-chain bridge','Cross-chain bridge（跨链桥）',
     'A mechanism for conveying messages or representations of asset claims between chains. It needs rules for verifying source-chain events and finality. Assets are not literally copied between ledgers: common designs lock/mint, burn/release or use liquidity. A bridge can connect L1s, L2s or sidechains; it is not itself an L2 definition.',
     '在不同链之间传递消息或资产权益表示的机制，需要规定如何验证源链事件及最终性。不是把资产字节直接复制到另一账本，常见方式包括锁定 / 铸造、销毁 / 释放或流动性转移。桥可连接 L1、L2、侧链，桥本身不是 L2 的定义。'),
    ('data-availability-definition','Data availability / DA','Data availability / DA（数据可用性）',
     'The ability to obtain the data needed for verification or state reconstruction under the protocol’s rules. A hash or validity proof is not the data itself. Availability during the required period differs from permanent archival storage; inspect the system’s actual publication, retention and recovery assumptions.',
     '按协议规则取得验证或重建状态所需数据的能力。哈希或有效性证明不是数据本身；所需时段内可用也不等于永久归档，应检查实际发布、保留及恢复假设。')]
    body='<p><strong>'+t('In one sentence: L1 is the base chain; L2 moves work off it with L1-enforced safeguards; Lightning is a Bitcoin channel-based L2, not a second blockchain.', '一句话：L1 是底层区块链；L2 在链外处理部分工作并借助 L1 强制执行保障；闪电网络是 Bitcoin 的支付通道型 L2，不是第二条区块链。')+'</strong></p>'
    body+='<nav class="jump-links scaling-term-links" aria-label="'+t('Key definitions','核心术语定义')+'">'+''.join('<a href="#'+ident+'">'+label+'</a>' for ident,label in [('layer-1','L1'),('layer-2','L2'),('lightning-definition',t('Lightning definition','闪电网络定义')),('bridge-definition',t('Bridge definition','跨链桥定义'))])+'</nav>'
    body+='<dl class="scaling-definitions">'+''.join('<div id="'+ident+'"><dt>'+t(en,zh)+'</dt><dd>'+t(a,b)+'</dd></div>' for ident,en,zh,a,b in entries)+'</dl>'
    body+='<p class="references">'+t('Definitions reviewed 30 November 2026. The broad term L2 includes channels; “L2 blockchain” usually means a chain-like design such as a rollup. Actual security depends on the deployed protocol, not its category alone.', '定义核验于 2026 年 11 月 30 日。广义 L2 包括通道；“L2 区块链”通常指 Rollup 等具有链形态的设计。实际安全性取决于已部署协议，而不只是所属类别。')+'</p>'
    body+='<p><a href="#lightning">'+t('Continue: Lightning channel implementation','继续：闪电网络通道实现')+'</a> · <a href="#rollups">'+t('Rollup implementation','Rollup 实现')+'</a> · <a href="#bridges">'+t('Bridge trust boundaries','跨链桥信任边界')+'</a></p>'
    return body
