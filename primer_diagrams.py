"""Redrawn beginner-friendly diagrams inspired by the supplied discussion."""
from diagram_core import node,arrow,flow,frame

def diagram(ident,lang):
    t=lambda en,zh:zh if lang=='zh' else en
    caption=t('Original teaching diagram. ','本站原创教学图。')
    if ident=='ledger':
        title=t('One administrator versus several independent verifiers','一个管理员，与多个独立验证者')
        body='<div class="viz-two"><div class="viz-zone neutral"><span class="viz-zone-label">'+t('CENTRALIZED DATABASE','中心化数据库')+'</span>'+node(t('A / B / other users','A / B / 其他用户'),t('Submit requests','提交请求'))+arrow('','down')+node(t('Central administrator','中心管理员'),t('Decides the accepted database updates','管理被接受的数据库更新'),'neutral')+'</div><div class="viz-zone protected"><span class="viz-zone-label">'+t('REPLICATED BLOCKCHAIN LEDGER','区块链复制账本')+'</span>'+node(t('Signed requests','签名请求'),t('Shared rules, not a single trusted writer','共同规则，而非单个可信写入者'))+arrow('','down')+'<div class="primer-peers">'+node(t('Node A','节点 A'),t('Verify + copy','验证 + 副本'))+node(t('Node B','节点 B'),t('Verify + copy','验证 + 副本'))+node(t('Node C','节点 C'),t('Verify + copy','验证 + 副本'))+'</div><div class="viz-strip">'+t('Agree on accepted history under the consensus assumptions','在共识假设下认可同一段历史')+'</div></div></div>'
        caption+=t('Multiple replicas alone do not guarantee decentralized control: inspect validators, administrators and upgrade powers.','多份副本本身不保证控制权去中心化，仍需检查验证者、管理员及升级权。')
    elif ident=='simple-chain':
        title=t('Append a new block, retaining a link to the previous hash','追加新区块，同时保留对前一个哈希的引用')
        body=flow([node(t('Block 1','区块 1'),'Data₁ · prev=h₀<br>hash=h₁','neutral'),arrow(t('Append','追加')),node(t('Block 2','区块 2'),'Data₂ · prev=h₁<br>hash=h₂','neutral'),arrow(t('Append','追加')),node(t('Block 3','区块 3'),'Data₃ · prev=h₂<br>hash=h₃','protected')])
        caption+=t('Rightward arrows show append order; each prev field references the block on its left. hᵢ are symbols, not invented hash outputs.','向右箭头表示追加顺序；各 prev 字段引用左侧区块。hᵢ 是符号，不是假造的哈希计算值。')
    elif ident=='simple-flow':
        title=t('A asks to transfer 100: the request becomes shared history','A 请求转账 100：请求如何变成共同历史')
        body=flow([node(t('Construct + sign','构造 + 签名'),t('A authorizes “pay B 100”','A 授权“向 B 转 100”'),'neutral'),arrow(),node(t('Propagate + check','传播 + 检查'),t('Signature, funds, replay rules','签名、资金、防重放规则')),arrow(),node(t('Order + propose','排序 + 提议'),t('Group requests into a block','把请求组织进区块'))])+flow([node(t('Validate + adopt','验证 + 接受'),t('Check execution and consensus','检查执行与共识')),arrow(),node(t('Append + update','追加 + 更新'),t('History grows; state changes','历史增加，状态变化'),'protected'),arrow(),node(t('Verify the result','核验结果'),t('Inclusion, success, finality','包含、成功、最终性'),'protected')])
        # Separate the two rows with an explicit connector; otherwise the reading order is ambiguous.
        body=body.replace('</div><div class="viz-flow">','</div>'+arrow(t('Continue with the proposed block','接着处理提议区块'),'down')+'<div class="viz-flow">',1)
        caption+=t('A public-chain teaching path, not six mandatory wire messages. Real protocol orders differ; the detailed flow below covers that distinction.','公链教学流程，不是六条强制网络消息。真实协议顺序可能不同，下文详细流程保留这些区别。')
    elif ident=='balances':
        title=t('History is appended; current balances are updated','历史采用追加，当前余额则发生变化')
        def balance(title,a,b,tone):
            return '<div class="viz-zone '+tone+'"><span class="viz-zone-label">'+title+'</span><div class="primer-balance"><span>A<strong>'+a+'</strong></span><span>B<strong>'+b+'</strong></span></div></div>'
        body='<div class="viz-two">'+balance(t('BEFORE','上链前'),'1000','0','neutral')+balance(t('AFTER A SUCCESSFUL TRANSFER','成功转账后'),'900','100','protected')+'</div><div class="viz-lane">'+flow([node(t('Old accepted blocks','原已接受区块'),t('Keep the accepted prefix','保留已接受前缀'),'neutral'),arrow(t('Append','追加')),node(t('New block','新区块'),t('A → B: 100','A → B：100'),'protected')])+'</div>'
        caption+=t('Account-style toy units with fees omitted, not a fiat transfer. Normal extension preserves the prefix; unfinalized suffixes may be reorganized.','使用账户式教学单位并忽略费用，不是法币转账。正常扩展保留前缀，未最终确认的后缀仍可能重组。')
    else:raise KeyError(ident)
    return frame(lang,'viz-primer-'+ident,title,body,caption,'https://bitcoin.org/bitcoin.pdf','Bitcoin / state-machine teaching model').replace('class="knowledge-viz"','class="knowledge-viz foundation-viz primer-viz"',1)
