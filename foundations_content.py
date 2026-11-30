"""Original bilingual foundations expansion, reviewed 2026-11-30."""
from html import escape
FABRIC_COMMIT='33c97944e427ef2bd7314c61d5a87e0880999d38'
TOOLS=[
('block-header','Bitcoin · headers and Merkle trees','https://developer.bitcoin.org/reference/block_chain.html','bitcoin','Inspect the header link and TXID-based Merkle construction.','检查区块头链接与基于 TXID 的 Merkle 构造。','Bitcoin-specific rules, not a universal block format.','Bitcoin 专属规则，不是所有链的通用格式。'),
('ct-tree','RFC 9162 · Merkle tree definitions','https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1','standards','Understand leaf/internal-node domain separation and inclusion proofs.','理解叶子 / 内部节点域分离及包含性证明。','Certificate Transparency construction; not Bitcoin consensus.','用于证书透明度的构造，并非 Bitcoin 共识算法。'),
('eth-trie','Ethereum · Merkle Patricia Trie','https://ethereum.org/en/developers/docs/data-structures-and-encoding/patricia-merkle-trie/','ethereum','Distinguish state, transaction and receipt commitments.','区分状态、交易及收据承诺。','Execution-layer tries are not ordinary binary Merkle trees.','执行层 Trie 不是普通二叉 Merkle 树。'),
('fabric-flow','Fabric · transaction flow','https://hyperledger-fabric.readthedocs.io/en/latest/txflow.html','standards','Compare endorse → order → validate → commit.','比较背书 → 排序 → 验证 → 提交。','An ordered invalid transaction may remain in a block without updating world state.','已排序的无效交易可保留在区块中，但不更新世界状态。'),
('fabric-hash','Fabric · pinned block data hash implementation','https://github.com/hyperledger/fabric/blob/'+FABRIC_COMMIT+'/protoutil/blockutils.go','standards','Read flat hashing and transaction well-formedness checks together.','同时阅读平坦哈希与交易格式校验。','Pinned source, not a claim that a historical vulnerability remains unpatched.','固定源码，不表示历史漏洞尚未修复。'),
('fabric-crosslink','Fabric · crosslinking advisory','https://github.com/hyperledger/fabric/security/advisories/GHSA-v9w2-543f-h69m','security','Understand CVE-2023-46132 as a structured-encoding failure.','把 CVE-2023-46132 理解为结构化编码问题。','Historical issue; initial fixes were 2.2.14 and 2.5.5.','历史问题，首批修复版本为 2.2.14 和 2.5.5。')]

def helpers(lang):
    t=lambda en,zh:zh if lang=='zh' else en
    p=lambda *xs:''.join('<p>'+x+'</p>' for x in xs)
    def table(head,rows):return '<div class="table-wrap" tabindex="0"><table><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    code=lambda s:'<pre><code>'+escape(s.strip())+'</code></pre>'
    return t,p,table,code

def layer_definition(lang,detailed=False):
    t,p,table,code=helpers(lang)
    body=p(t('<strong>Layer 1 (L1)</strong> is the base blockchain: its nodes validate blocks and state transitions under its own protocol and consensus. Bitcoin and Ethereum mainnet are examples. Execution/consensus clients are components of Ethereum L1, not L1 versus L2.', '<strong>Layer 1（L1）</strong>是基础区块链：节点依据自身协议与共识验证区块和状态转换。Bitcoin、Ethereum 主网是例子。Ethereum 的执行 / 共识客户端是 L1 内部组件，不是 L1 / L2 的区别。'),
    t('<strong>Layer 2 (L2)</strong> moves some execution or repeated updates off the base chain while using L1-enforced settlement or dispute rules. This site uses the security-derived meaning: a faster connected chain is not automatically L2. A rollup is not simply a hash periodically posted to L1.', '<strong>Layer 2（L2）</strong>把部分执行或高频状态更新移出基础链，同时利用 L1 强制执行的结算或争议规则。本站采用强调安全来源的定义：连接主链的快链不自动是 L2；Rollup 也不是定期往 L1 放一个哈希就算完成。'))
    if detailed:
        from scaling_terms import definitions
        body=definitions(lang)
    body+=table([t('Design','设计'),t('What L1 enforces','L1 强制执行什么'),t('Additional conditions','额外条件')],[
    ('L1',t('Its own validity, ordering and consensus','自身有效性、排序与共识'),t('Base-chain security and availability assumptions','基础链的安全与可用性假设')),
    ('Rollup',t('State commitments with fault/validity proof rules and an exit mechanism','状态承诺、欺诈 / 有效性证明规则及退出机制'),t('L1 data publication, working proof paths; inspect upgrades, sequencer failure and censorship exits','向 L1 发布数据、可工作的证明路径；检查升级权、排序器故障与抗审查退出')),
    ('Lightning / channels',t('Funding outputs and enforceable channel settlement / dispute transactions','注资输出及可强制执行的通道结算 / 争议交易'),t('Not a general L2 blockchain; liquidity, latest state and timely monitoring matter','不是通用 L2 区块链；依赖流动性、最新状态及及时监控')),
    ('Sidechain',t('Usually bridge rules, not independent-chain execution correctness','通常是桥规则，而不是独立链执行正确性'),t('Has its own consensus; EVM compatibility does not imply Ethereum security inheritance','具有自身共识；EVM 兼容不等于继承 Ethereum 安全')),
    ('Validium',t('Validity proof checks, but not L1 availability of the execution data','验证有效性证明，但执行数据不由 L1 提供可用性保障'),t('External data availability can prevent reconstruction / exits; not equivalent to a rollup','外部数据可用性可能阻碍重建 / 退出，不能等同于 Rollup'))])
    body+=p(t('For an Ethereum rollup, separate <em>sequencer acknowledgement → data included on L1 → proof/challenge conditions satisfied → L1 finality / withdrawal eligibility</em>. These are different milestones, not a universal fixed ordering of UI labels. Validity proofs do not automatically provide privacy; “L2” does not remove bridge-contract or upgrade-key risk.', '对 Ethereum Rollup，应区分<em>排序器确认 → 数据进入 L1 → 证明 / 挑战条件满足 → L1 最终性 / 可提款</em>等里程碑；它们不是所有产品界面都采用的固定标签顺序。有效性证明不自动提供隐私，“L2”也不会消除桥合约或升级密钥风险。'))
    if detailed:
        from foundations_diagrams import diagram
        body+=diagram('foundation-layers',lang)
        return ('l1-l2',t('Start with definitions: L1, L2 and Lightning','先看定义：L1、L2 与闪电网络'),t('Distinguish base chains, scaling protocols, channel networks and bridges.','区分基础链、扩容协议、通道网络与跨链桥。'),body,('scaling','bolt0','bolt2','bridges'),None)
    return ('l1-l2',t('L1 and L2: identify the source of security','L1 与 L2：先看安全从哪里来'),t('A settlement relationship, not a software-stack or speed label.','这是结算与安全关系，不是软件分层或速度标签。'),body,('scaling','bolt2'),'foundation-layers')

def augment(rows,lang):
    t,p,table,code=helpers(lang)
    extra=[]
    def add(id,title,intro,body,refs,viz):extra.append((id,title,intro,body,refs,viz))
    add('chain-merkle',t('Across blocks: a chain; inside a block: commitments','区块之间是链，区块内部是数据承诺'),t('Two hash relationships solve different problems; neither alone establishes consensus.','两种哈希关联解决不同问题，单靠任何一种都不能建立共识。'),
    p(t('The next header references the previous header hash. A header also commits to its own data, for example through a transaction Merkle root. The diagram follows a Bitcoin-like model and omits other fields; it is not a universal block schema. The arrows indicate references, not network messages.', '后一区块头引用前一区块头的哈希；区块头还通过交易 Merkle Root 等字段承诺自身数据。图采用类 Bitcoin 模型并省略其他字段，不是所有区块链的统一格式。箭头表示引用，而非网络消息。'),
    t('A Merkle tree hashes leaves, combines ordered child hashes, and repeats until one root remains. Under the hash and encoding assumptions, changing one committed item changes its authentication path and root. Anyone can compute a new root; the root must be authenticated by an accepted header or another trusted checkpoint.', 'Merkle 树对叶子求哈希，再按顺序合并子哈希，直到得到根。在哈希及编码假设成立时，修改一个被承诺条目会改变其路径与根。任何人都能计算新根，因此根仍需由被接受的区块头或可信检查点认证。'))+
    table([t('System','系统'),t('Data commitment','数据承诺'),t('Do not confuse','不要混淆')],[
    ('Bitcoin',t('TXID-based binary Merkle tree in the header','区块头内基于 TXID 的二叉 Merkle 树'),t('Uses SHA256d and Bitcoin-specific odd-leaf rules; SegWit witness data has a separate commitment','使用 SHA256d 及 Bitcoin 专属奇数叶处理；SegWit witness 数据另有承诺')),
    ('Ethereum',t('Execution header includes transactionsRoot, receiptsRoot and stateRoot','执行区块头包含 transactionsRoot、receiptsRoot、stateRoot'),t('Uses authenticated tries, not the binary teaching tree below; contract storage is reached through account state','使用认证 Trie，不是下方教学二叉树；合约存储根通过账户状态关联')),
    ('Fabric',t('DataHash commits to block data with a flat hash','DataHash 通过平坦哈希承诺区块数据'),t('Not a binary Merkle root; transaction format checks are part of safe validation','不是二叉 Merkle Root；交易格式校验也是安全验证的一部分'))]),('block-header','eth-trie','fabric-hash'),'foundation-chain')
    add('merkle-proof',t('Prove one transaction without downloading every transaction','不下载全部交易，也能验证一笔交易的包含关系'),t('For T3 among four leaves, the siblings are h4 and h12, with their left/right positions.','四个叶子中验证 T3，只需兄弟哈希 h4、h12 及其左右位置。'),
    p(t('Given T3 and the proof, recompute h3, then h34, then the root; compare with the root in the authenticated header. Order matters: H(h3 || h4) differs from H(h4 || h3). This proves inclusion under that root, not transaction authorization, successful execution, finality or real-world truth.', '拿到 T3 与证明后，依次计算 h3、h34 和根，再与已认证区块头中的根比较。顺序很重要：H(h3 || h4) 与 H(h4 || h3) 不同。这证明的是该根下的包含关系，不单独证明交易授权、执行成功、最终性或现实信息真实。'))+
    code('''# Four-leaf TEACHING tree; not Bitcoin serialization/consensus
leaf(x)   = SHA256(0x00 || x)
node(l,r) = SHA256(0x01 || l || r)
h3 = leaf(T3)
h34 = node(h3, proof.h4)       # sibling on the right
candidate = node(proof.h12, h34)  # sibling on the left
accept_inclusion = (candidate == authenticated_root)''')+
    p(t('These domain tags distinguish leaf inputs from internal-node inputs, following the CT-style design principle. A complete implementation must also specify leaf count, tree shape, ordering and proof encoding. Do not silently replace Bitcoin rules with this teaching scheme.', '这里借用 CT 风格的域分离原则，用不同前缀区分叶子与内部节点输入。完整实现还必须规定叶子数量、树形、顺序和证明编码，不能用此教学构造替代 Bitcoin 的规则。'),
    t('For a balanced binary tree with 2^k leaves, an inclusion path contains k sibling hashes. At 1,048,576 leaves, 20 × 32 = 640 bytes of sibling hashes suffice, excluding the target data, positions, header and other metadata. Tree construction still processes all leaves; logarithmic proof size does not mean logarithmic construction cost.', '平衡二叉树有 2^k 个叶子时，包含路径为 k 个兄弟哈希。1,048,576 个叶子只需 20 × 32 = 640 字节兄弟哈希，不含目标数据、位置、区块头等元数据。建树仍需处理所有叶子，证明体积对数级不等于建树成本对数级。')),
    ('ct-tree','bitcoin-paper'),'foundation-proof')
    add('onchain-flow',t('From a signed request to an accepted state transition','从签名请求到被接受的状态转换'),t('Receiving a transaction hash is not the same as being on-chain, successful or final.','收到交易哈希，不等于已上链、执行成功或最终确认。'),
    '<ol class="foundation-steps">'+''.join('<li>'+t(en,zh)+'</li>' for en,zh in [
    ('<strong>Construct.</strong> Choose chain, destination, value/call data, nonce or UTXO inputs, and fee policy. For a document anchor, compute a file digest locally and place the digest plus schema/version context in the request; the file need not be stored on-chain.', '<strong>构造。</strong>选择链、目标、金额 / 调用数据、nonce 或 UTXO 输入及费用策略。文件存证可先在本地算摘要，将摘要及格式 / 版本上下文写入请求，不必把原文件存上链。'),
    ('<strong>Authorize.</strong> The wallet signs the specified payload. Inspect what is actually signed; an address, UI message or unsigned transaction ID is not equivalent to authorization.', '<strong>授权。</strong>钱包对规定载荷签名。检查实际签署内容，地址、界面提示或未签名交易 ID 不等于授权。'),
    ('<strong>Submit and propagate.</strong> Send to a node/RPC; preliminary checks may reject it. A local mempool is not a globally identical queue. A transaction can remain pending, be replaced or be dropped.', '<strong>提交与传播。</strong>发送给节点 / RPC，初检可能拒绝。本地 mempool 不是全网一致队列；交易可能等待、被替换或被丢弃。'),
    ('<strong>Propose a block.</strong> A miner / proposer selects and orders transactions under protocol rules. Nodes independently validate block and transaction rules and compute execution/state effects. Ordering alone does not make an invalid spend valid.', '<strong>提议区块。</strong>矿工 / 提议者按协议选择及排列交易。节点独立验证区块与交易规则，计算执行 / 状态效果。排序不能让无效支出变有效。'),
    ('<strong>Adopt and persist.</strong> Apply fork-choice / consensus rules, store the block and update the current state for applicable effects. Ethereum records receipts; an included reverted call has a failed execution status even though gas is charged and the sender nonce is consumed.', '<strong>接受与持久化。</strong>应用分叉选择 / 共识规则，保存区块并更新适用状态。Ethereum 生成收据：已打包但 revert 的调用仍是执行失败，虽会消耗 Gas 并推进发送者 nonce。'),
    ('<strong>Confirm independently.</strong> Check chain ID, transaction, block, receipt/status and confirmation/finality policy through a trusted verification path. An unfinalized block can be reorganized; do not infer finality from one explorer badge.', '<strong>独立确认。</strong>通过可信验证路径检查 Chain ID、交易、区块、收据 / 状态及确认 / 最终性要求。未最终确认区块可能重组，不要把单个浏览器标记当作最终性。')])+'</ol>'+
    table([t('Object','对象'),t('Before → after a successful transfer','成功转账前 → 后'),t('Meaning','含义')],[
    (t('History','历史'),t('Accepted prefix → prefix + new block','已接受前缀 → 前缀 + 新区块'),t('Normal extension appends; a reorganization can replace an unfinalized suffix','正常扩展采用追加；重组可能替换未最终确认的后缀')),
    (t('Toy balances','教学余额'),t('A=1000, B=0 → A=900, B=100','A=1000、B=0 → A=900、B=100'),t('Illustration omits fees; actual Ethereum debit also includes the fee','示意忽略手续费；实际 Ethereum 发送者还需扣除费用')),
    (t('Authenticated state','认证状态'),t('Old state commitment → new state commitment','旧状态承诺 → 新状态承诺'),t('Bitcoin instead updates the UTXO set; it has no Ethereum-style account stateRoot in its header','Bitcoin 更新 UTXO 集，区块头没有 Ethereum 式账户 stateRoot')),
    (t('Document anchor','文件存证'),t('Local file → an on-chain digest record','本地文件 → 链上摘要记录'),t('Rehash the exact bytes to check consistency; this does not certify the document contents or preserve the off-chain file','重新计算相同字节摘要核验一致性；不认证文件内容，也不保管链下原文件'))])+
    p(t('<strong>Fabric uses a different order:</strong> proposal and endorsement simulation → ordering service → peer validation of endorsement/read-set constraints → block commit; only valid write sets change world state. An invalid transaction can remain recorded in the block. Do not copy the Ethereum execution order onto Fabric.', '<strong>Fabric 顺序不同：</strong>提案与背书模拟 → 排序服务 → Peer 验证背书 / 读集约束 → 提交区块；只有有效写集更新世界状态。无效交易可仍保留在区块中，不要把 Ethereum 执行顺序直接套给 Fabric。')),
    ('eth-tx','fabric-flow','bitcoin-tx'),'foundation-flow')
    add('tamper-resistance',t('Tamper-evident is not magically immutable','可发现篡改，不等于魔法般不可修改'),t('Hashes detect inconsistency; signatures and consensus determine what others accept.','哈希揭示不一致，签名及共识决定别人接受什么。'),
    p(t('Changing T2 changes its leaf, ancestors and root. Keeping the old header makes the body/root comparison fail. Updating that root changes the header hash, so a later header retaining the old reference no longer links correctly. This reasoning assumes the specified encoding and cryptographic properties, not just a hash-function name.', '修改 T2 会改变叶子、祖先及根。保留旧区块头，正文与根的校验不符；更新根又改变区块头哈希，后继头中保留的旧引用就不再匹配。此推理依赖规定的编码与密码学性质，不只是某个哈希算法名称。'),
    t('An attacker can recompute every hash in a local copy. That repairs internal links, not authorization or acceptance. Full nodes still reject invalid signatures, invalid spends or invalid state transitions. Replacing a history of otherwise valid blocks must satisfy the chain’s consensus/fork-choice assumptions, such as cumulative work or the relevant stake/finality rules.', '攻击者可以重算本地副本的所有哈希。这能修好内部链接，却不自动获得授权或网络接受。全节点仍会拒绝无效签名、支出或状态转换；即使候选区块都有效，替换历史仍须满足累计工作量或相应质押 / 最终性等共识与分叉选择条件。'))+
    table([t('Mechanism','机制'),t('Provides','提供什么'),t('Does not prove alone','单独不能证明什么')],[
    (t('Hash + canonical encoding','哈希 + 无歧义编码'),t('A binding commitment to precisely defined bytes/structure','对明确定义字节 / 结构的绑定承诺'),t('Who authorized it, or which competing history is accepted','由谁授权、哪条竞争历史被接受')),
    (t('Digital signature','数字签名'),t('Authorization by the relevant private key under the signature scheme','在签名方案下由相应私钥授权'),t('Human intent, key safety, solvency or absence of double spending','人的真实意图、密钥安全、偿付能力或没有双花')),
    (t('Validation + consensus','验证 + 共识'),t('Enforced validity plus agreement/finality under stated assumptions','执行有效性规则，并在给定假设下达成一致 / 最终性'),t('Real-world truth, privacy or perfect availability','现实信息真实、隐私或绝对可用性'))])+
    p(t('“On-chain” is not synonymous with “true”: a false report can be faithfully preserved. A digest is not encryption, and low-entropy data may be guessable. Corrections normally add compensating records instead of deleting history. For a hands-on distinction, use the <a href="labs.html#chain">local relinking lab</a>.', '“已上链”不等于“真实”：假报告也能被忠实保存。摘要不是加密，低熵数据还可能被猜测。纠错通常新增补偿记录，而非删除历史。可用<a href="labs.zh.html#chain">本地重链练习</a>亲自比较。')),
    ('bitcoin-paper','consensus','pos'),'foundation-tamper')
    add('fabric-datahash',t('Fabric DataHash: a commitment is not necessarily a Merkle root','Fabric DataHash：数据承诺不一定是 Merkle Root'),t('A historical encoding bug illustrates why exact bytes and boundaries matter.','历史编码漏洞说明：确切字节与边界同样重要。'),
    p(t('In the reviewed Fabric implementation, ComputeBlockDataHash hashes the concatenated transaction-envelope byte strings with SHA-256; it does not build a binary Merkle tree. Consequently this field alone does not provide a logarithmic per-transaction Merkle path. Not using a tree is a design choice, not intrinsically a vulnerability.', '在所核对的 Fabric 实现中，ComputeBlockDataHash 对拼接的交易 Envelope 字节串计算 SHA-256，并不构建二叉 Merkle 树，因此仅靠此字段无法提供对数长度的单交易 Merkle 路径。不用树是设计选择，本身不等于漏洞。'),
    t('CVE-2023-46132 allowed crafted cross-linked transaction encodings to preserve the hashed bytes while changing peer interpretation and world state. This was not a SHA-256 collision. Initial fixes in 2.2.14 and 2.5.5 added validation; the pinned source checks transaction form before hashing and compares parsed/re-serialized envelopes with raw bytes. The flat hash remains.', 'CVE-2023-46132 利用精心构造的交易交叉链接编码，在保持哈希输入字节不变的同时改变 Peer 解析及世界状态，并非 SHA-256 碰撞。首批修复 2.2.14、2.5.5 增加校验；固定源码先检查交易格式，并比较 Envelope 解析 / 重序列化结果与原字节，仍保留平坦哈希。'))+
    code('''# Encoding illustration only — these are NOT valid Fabric transactions
[ b"AB", b"C" ]  -> b"ABC"
[ b"A", b"BC" ]  -> b"ABC"  # identical input, not a hash collision

# A possible NEW-format design, not Fabric's deployed repair:
encode(items) = u64be(len(items)) || concat(u64be(len(x)) || x for x in items)
commitment = SHA256(domain_tag || encode(items))''')+
    p(t('For a new format, count/length framing and domain tags can bind structure without a tree; a safely specified tree additionally enables short inclusion proofs. Existing ledgers cannot silently change hashing rules without compatibility consequences. Review date: 30 November 2026; implementation pinned to commit '+FABRIC_COMMIT+'.', '设计新格式时，数量 / 长度编码与域标签可以在不用树的情况下绑定结构，安全定义的树则额外支持短包含证明。已有账本不能无视兼容性直接换哈希规则。核验日期：2026 年 11 月 30 日；实现固定为提交 '+FABRIC_COMMIT+'。')),
    ('fabric-hash','fabric-crosslink'),'foundation-fabric')
    layers=layer_definition(lang)
    suffix='.zh' if lang=='zh' else ''
    layers=(*layers[:3],layers[3]+p('<a href="scaling'+suffix+'.html#l1-l2">'+t('Continue with L1/L2 classification and rollup mechanics','继续阅读 L1 / L2 分类及 Rollup 机制')+'</a>'),*layers[4:])
    from primer_content import primer
    from primer_math import deep_equations
    formulae=deep_equations(lang)
    extra=[(a,b,c,formulae.get(a,'')+d,refs,viz) for a,b,c,d,refs,viz in extra]
    return [primer(lang),rows[0],*extra,rows[1],layers,rows[2]]
