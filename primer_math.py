"""Native, accessible MathML: no remote scripts or client-side typesetter."""
from html import escape as e

def mi(x):return '<mi>'+e(str(x))+'</mi>'
def mn(x):return '<mn>'+e(str(x))+'</mn>'
def mo(x):return '<mo>'+e(str(x))+'</mo>'
def text(x):return '<mtext>'+e(x)+'</mtext>'
def sub(x,i):return '<msub>'+mi(x)+'<mrow>'+text(i)+'</mrow></msub>'
def call(name,*args):return '<mrow><mi mathvariant="normal">'+e(name)+'</mi><mo>(</mo>'+mo(',').join(args)+'<mo>)</mo></mrow>'
def row(*xs):return '<mrow>'+''.join(xs)+'</mrow>'
def eq(ident,label,expression,explanation):
    return f'<div class="foundation-equation" id="{ident}"><div class="equation-label">{label}</div><div class="equation-scroll" tabindex="0" role="region" aria-label="{e(label)}"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="{e(label)}">{expression}</math></div><p>{explanation}</p></div>'

def deep_equations(lang):
    t=lambda en,zh:zh if lang=='zh' else en
    # Actual header fields are encoded; the illustrative H does not replace a chain's rules.
    chain=eq('eq-header',t('Header commitment: bind the previous block and this block’s data','区块头承诺：绑定前一区块及本区块数据'),row(sub('R','n'),mo('='),call('MerkleRoot',sub('TX','1'),mo('…'),sub('TX','m'))),t('Rₙ summarizes the transaction list for the binary-tree example. Ethereum and Fabric use their own structures as compared below.','Rₙ 概括此二叉树示例的交易列表；Ethereum 与 Fabric 的实际结构见下方对照。'))
    chain+=eq('eq-header-hash',t('A more realistic header dependency','更接近实际区块头的依赖关系'),row(sub('h','n'),mo('='),call('H',call('encode',sub('h','n−1'),sub('R','n'),text('other header fields')))),t('This expresses the dependencies, not an executable Bitcoin header formula. Use the exact header serialization and hash algorithm specified by the chain.','这是依赖关系，不是可直接执行的 Bitcoin 区块头公式；必须采用对应链规定的区块头序列化与哈希算法。'))
    merkle=eq('eq-merkle-leaf',t('Teaching tree: hash a leaf','教学树：计算叶子'),row(sub('h','i'),mo('='),call('SHA256',row(text('0x00'),mo('∥'),sub('T','i')))),t('The 0x00 prefix separates leaf inputs from internal nodes. Tᵢ is the exact serialized item.','0x00 前缀区分叶子与内部节点输入，Tᵢ 为条目的确切序列化字节。'))
    merkle+=eq('eq-merkle-root',t('Teaching tree: combine children into the root','教学树：合并子节点得到根'),'<mtable columnalign="left"><mtr><mtd>'+row(sub('h','12'),mo('='),call('SHA256',row(text('0x01'),mo('∥'),sub('h','1'),mo('∥'),sub('h','2'))))+'</mtd></mtr><mtr><mtd>'+row(sub('h','34'),mo('='),call('SHA256',row(text('0x01'),mo('∥'),sub('h','3'),mo('∥'),sub('h','4'))))+'</mtd></mtr><mtr><mtd>'+row(mi('R'),mo('='),call('SHA256',row(text('0x01'),mo('∥'),sub('h','12'),mo('∥'),sub('h','34'))))+'</mtd></mtr></mtable>',t('Read bottom-up in the tree: four leaves → two parents → one root. These are the same domain-separated formulas used by the pseudocode below, not Bitcoin’s SHA256d construction.','沿树自底向上：四个叶子 → 两个父节点 → 一个根。与下方伪代码采用相同域分离规则，不是 Bitcoin 的 SHA256d 构造。'))
    tamper=eq('eq-tamper',t('Changing data makes the retained next-link inconsistent','修改数据，使保留的后继引用不再匹配'),'<mtable columnalign="left"><mtr><mtd>'+row(sub('D','i'),mo('≠'),sub('D′','i'),mo('⇒'),sub('h','i'),mo('≠'),sub('h′','i'))+'</mtd></mtr><mtr><mtd>'+row(sub('prev','i+1'),mo('='),sub('h','i'),mo('≠'),sub('h′','i'))+'</mtd></mtr></mtable>',t('The first line holds with overwhelming probability under the hash/encoding assumptions, not as an absolute collision-free theorem. The second line keeps the original next block unchanged; rebuilding it is a different operation.','第一行在哈希 / 编码假设下以压倒性概率成立，并非“绝无碰撞”的数学定理。第二行保留原后继区块不变；重建后继是另一项操作。'))
    fabric=eq('eq-fabric-datahash',t('Fabric flat commitment, not a binary Merkle root','Fabric 平坦承诺，不是二叉 Merkle Root'),row(mi('DataHash'),mo('='),call('SHA256',row(sub('TX','1'),mo('∥'),sub('TX','2'),mo('∥'),mo('⋯'),mo('∥'),sub('TX','m')))),t('TXᵢ denotes serialized envelope bytes. Read this together with the repaired transaction-format validation; the formula alone is not the entire acceptance rule.','TXᵢ 表示序列化 Envelope 字节；必须结合修复后的交易格式校验阅读，公式本身不是完整接受规则。'))
    return {'chain-merkle':chain,'merkle-proof':merkle,'tamper-resistance':tamper,'fabric-datahash':fabric}
