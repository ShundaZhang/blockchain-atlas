"""Original HTML/SVG diagrams. All labels have EN/中文 equivalents."""
from html import escape
from diagram_core import node,arrow,flow,frame,sequence
from catalog import SOURCES

def diagram(ident,lang):
    t=lambda en,zh:zh if lang=='zh' else en
    caption=t('Original teaching diagram; simplified, not a protocol packet trace.','本站原创教学图；经过简化，不是协议抓包。')
    if ident=='foundation-chain':
        title=t('One header chain, one transaction tree','一条区块头链，一棵交易树')
        def box(x,y,w,h,a,b='',tone=False):
            color='#bf541b' if tone else '#21776d'
            return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="white" stroke="{color}" stroke-width="2"/><text x="{x+w/2}" y="{y+30}" text-anchor="middle" font-size="20" font-weight="700" fill="{color}">{escape(a)}</text>'+ (f'<text x="{x+w/2}" y="{y+58}" text-anchor="middle" font-size="17" fill="#22374a">{escape(b)}</text>' if b else '')
        def line(x1,y1,x2,y2):return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#526779" stroke-width="2" fill="none" marker-end="url(#chain-arrow)"/>'
        body='<div class="foundation-svg-scroll" tabindex="0" role="region" aria-label="'+t('Scrollable chain and tree diagram','可横向滚动的链与树示意图')+'"><svg class="foundation-tree" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 650" role="img" aria-labelledby="tree-title tree-desc"><title id="tree-title">'+title+'</title><desc id="tree-desc">'+t('Three headers point backward. Four transaction hashes combine into the root committed by the middle header.','三个区块头向前引用；四个交易哈希合并成根，由中间的区块头承诺。')+'</desc><defs><marker id="chain-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#526779"/></marker></defs><g font-family="system-ui,sans-serif">'
        body+=box(20,30,250,118,t('Header n−1','区块头 n−1'),'hash = B(n−1)')+box(355,30,250,118,t('Header n','区块头 n'),'prev = B(n−1)')+box(690,30,250,118,t('Header n+1','区块头 n+1'),'prev = B(n)')
        body+='<text x="480" y="128" text-anchor="middle" font-size="19" fill="#bf541b">Merkle Root = R</text>'+line(348,86,277,86)+line(683,86,612,86)
        body+=box(360,240,240,75,'R = H(h12 || h34)')+line(480,232,480,155)
        body+=box(130,385,250,75,'h12 = H(h1 || h2)')+box(580,385,250,75,'h34 = H(h3 || h4)')+line(255,377,422,323)+line(705,377,538,323)
        for x,a,b in [(25,'h1 = H(T1)','T1'),(265,'h2 = H(T2)','T2'),(505,'h3 = H(T3)','T3'),(745,'h4 = H(T4)','T4')]:
            body+=box(x,530,190,75,a,b,tone=b=='T3')
        for a,b,c,d in [(120,522,200,468),(360,522,310,468),(600,522,650,468),(840,522,760,468)]:body+=line(a,b,c,d)
        body+='</g></svg></div><p class="viz-scroll-hint">'+t('Small screens: scroll the diagram horizontally. H is illustrative; use each chain’s actual serialization/hash rules.','小屏幕可横向滚动。H 为示意，实际需使用对应链的序列化与哈希规则。')+'</p>'
        ref='block-header'
    elif ident=='foundation-proof':
        title=t('T3 plus two siblings reconstructs the root','T3 加两个兄弟哈希，重建根')
        body='<div class="viz-two">'+node(t('Data to verify','待验证数据'),'T3','neutral')+node(t('Proof supplied','提供的证明'),'h4 ['+t('right','右')+'] · h12 ['+t('left','左')+']','protected')+'</div>'
        body+='<div class="viz-evidence">'+arrow('', 'down')+node('h3 = leaf(T3)',t('Hash the exact target bytes','哈希确切目标字节'))+arrow('','down')+node('h34 = node(h3, h4)',t('Use the right sibling','使用右侧兄弟哈希'))+arrow('','down')+node('R′ = node(h12, h34)',t('Use the left sibling','使用左侧兄弟哈希'))+arrow('','down')+node('R′ == '+t('authenticated R?','已认证的 R？'),t('Inclusion only; check the header’s trust separately','仅证明包含关系；另行检查区块头可信性'),'protected')+'</div>'
        ref='ct-tree'
    elif ident=='foundation-flow':
        title=t('A transaction’s path: request → accepted history','交易路径：请求 → 被接受的历史')
        actors=[(t('Wallet / client','钱包 / 客户端'),t('Construct and sign','构造与签名'),'neutral'),(t('Network / producer','网络 / 出块者'),t('Relay, select, propose','传播、选择、提议'),''),(t('Validating nodes','验证节点'),t('Check and adopt','检查与接受'),'protected')]
        body=sequence(lang,actors,[(0,0,t('Choose chain, inputs, destination and fees; sign','选择链、输入、目标及费用，签名')),(0,1,t('Submit signed request; pending is not inclusion','提交签名请求，等待中不等于已打包')),(1,1,t('Choose transaction order and construct proposal','选择交易顺序，构造区块提案')),(1,2,t('Distribute proposed block and execution commitments','分发提议区块与执行承诺')),(2,2,t('Verify signatures, state rules and block commitments','校验签名、状态规则及区块承诺')),(2,2,t('Apply fork choice / consensus; persist accepted effects','应用分叉选择 / 共识，保存已接受效果')),(2,0,t('Verify inclusion, result and finality separately','分别验证包含、执行结果与最终性'))])
        caption=t('Public-chain teaching path. Ethereum receipts and Bitcoin confirmations differ; Fabric endorses before ordering.','公链教学路径。Ethereum 收据与 Bitcoin 确认不同；Fabric 在排序前背书。')
        ref='eth-tx'
    elif ident=='foundation-tamper':
        title=t('Repairing hashes is not permission to rewrite history','重算哈希，不等于获得改写历史的许可')
        body='<div class="viz-lane"><span class="viz-lane-label">'+t('MODIFY DATA, KEEP THE ORIGINAL REFERENCES','修改数据，保留原引用')+'</span>'+flow([node('T2 → T2′',t('Transaction bytes change','交易字节改变'),'outside'),arrow(),node('h2 → h2′ → R′',t('Leaf and root change','叶子及根改变'),'outside'),arrow(),node(t('Body/header mismatch','正文 / 区块头不符'),t('Old root no longer matches','旧根不再匹配'),'outside')])+'</div>'
        body+='<div class="viz-lane"><span class="viz-lane-label">'+t('ALSO REBUILD EVERY LATER HEADER','同时重建后续区块头')+'</span>'+flow([node(t('New root and headers','新根与新区块头'),t('Recalculate all references','重算全部引用'),'neutral'),arrow(),node(t('Internally consistent','内部可以自洽'),t('A local hash chain can pass','本地哈希链可通过'),'neutral'),arrow(),node(t('Still must pass network rules','仍须通过网络规则'),t('Signatures · state validity · consensus','签名 · 状态有效性 · 共识'),'protected')])+'</div>'
        body+='<div class="viz-strip">'+t('Not “impossible to edit”: unacceptable to other honest nodes unless all applicable validity and consensus conditions are met.','不是“无法编辑”：若不满足全部适用有效性与共识条件，就不会被其他诚实节点接受。')+'</div>'
        ref='bitcoin-paper'
    elif ident=='foundation-fabric':
        title=t('Same bytes can hide different list boundaries','相同字节，可能隐藏不同列表边界')
        body='<div class="viz-two">'+node(t('List A: two items','列表 A：两个条目'),'[AB] [C]','neutral')+node(t('List B: two different items','列表 B：两个不同条目'),'[A] [BC]','outside')+'</div>'+arrow('','down')+node(t('Unframed concatenation: ABC','无边界拼接：ABC'),t('Same input → same SHA-256, without a collision','输入相同 → SHA-256 相同，并非碰撞'),'outside')+arrow('','down')+'<div class="viz-two">'+node(t('New format: bind boundaries','新格式：绑定边界'),t('Count + lengths / domain tags','数量 + 长度 / 域标签'),'protected')+node(t('Fabric repair: validate encoding','Fabric 修复：校验编码'),t('Check envelope form before accepting','接受前检查 Envelope 格式'),'protected')+'</div>'
        caption=t('ABC is an encoding illustration, not a valid Fabric transaction or a working exploit. A flat commitment need not be insecure.','ABC 仅说明编码原理，不是合法 Fabric 交易或可运行攻击。平坦承诺并非天然不安全。')
        ref='fabric-crosslink'
    elif ident=='foundation-layers':
        title=t('Rollup L2 and L1: separate execution from settlement','Rollup L2 与 L1：区分执行与结算')
        body='<div class="viz-zone neutral"><span class="viz-zone-label">L2 / ROLLUP</span>'+flow([node(t('User request','用户请求'),t('Signed on the L2','在 L2 签名')),arrow(),node(t('Sequencer + execution','排序器 + 执行'),t('Early acknowledgement','早期确认')),arrow(),node(t('Batch / state commitment','批次 / 状态承诺'),t('Data + proof/dispute path','数据 + 证明 / 争议路径'))])+'</div>'+arrow(t('Data and commitments; proof rules depend on the design','数据与承诺；证明规则取决于设计'),'down')+'<div class="viz-zone protected"><span class="viz-zone-label">L1 / ETHEREUM</span>'+flow([node(t('Data availability','数据可用性'),t('Protocol-governed publication','按协议发布')),arrow(),node(t('Settlement contracts','结算合约'),t('Proof / dispute / exit checks','证明 / 争议 / 退出校验')),arrow(),node(t('L1 consensus + finality','L1 共识 + 最终性'),t('Finalizes the L1 records','最终确定 L1 记录'))])+'</div><div class="viz-strip">'+t('Rollup example only: Lightning uses channels. A sidechain’s bridge does not make its own consensus Ethereum-secured.','此处仅画 Rollup：Lightning 使用通道。侧链有桥，不等于其自身共识由 Ethereum 保护。')+'</div>'
        ref='scaling'
    else: raise KeyError(ident)
    source=SOURCES[ref]
    return frame(lang,'viz-'+ident,title,body,caption,source[2],source[0]).replace('class="knowledge-viz"','class="knowledge-viz foundation-viz"',1)
