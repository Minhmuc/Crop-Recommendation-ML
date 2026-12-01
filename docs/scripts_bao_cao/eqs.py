"""14 công thức mới dưới dạng MathML -> OMML (MML2OMML.XSL của Office)."""
from lxml import etree

XSL = etree.XSLT(etree.parse('C:/Program Files/Microsoft Office/root/Office16/MML2OMML.XSL'))
NS = 'http://www.w3.org/1998/Math/MathML'

def i(x): return f'<mi>{x}</mi>'
def n(x): return f'<mn>{x}</mn>'
def o(x): return f'<mo>{x}</mo>'
def t(x): return f'<mi mathvariant="normal">{x}</mi>'          # chữ đứng (tên hàm, chữ viết)
def r(*a): return '<mrow>' + ''.join(a) + '</mrow>'
def fr(a, b): return f'<mfrac>{r(a)}{r(b)}</mfrac>'
def sb(a, b): return f'<msub>{r(a)}{r(b)}</msub>'
def sp(a, b): return f'<msup>{r(a)}{r(b)}</msup>'
def ssp(a, b, c): return f'<msubsup>{r(a)}{r(b)}{r(c)}</msubsup>'
def sq(a): return f'<msqrt>{r(a)}</msqrt>'
def un(a, b): return f'<munder>{r(a)}{r(b)}</munder>'
def uo(a, b, c): return f'<munderover>{r(a)}{r(b)}{r(c)}</munderover>'
def p(*a): return '<mfenced open="(" close=")" separators=""><mrow>' + ''.join(a) + '</mrow></mfenced>'
def SUM(lo, hi=None): return uo(o('∑'), lo, hi) if hi else un(o('∑'), lo)
def ARGMAX(): return un(t('arg') + o('\u2009') + t('max'), i('c') + o('∈') + i('𝒴'))
def binom(a, b): return f'<mrow><mo>(</mo><mfrac linethickness="0">{r(a)}{r(b)}</mfrac><mo>)</mo></mrow>'
cP = lambda *a: i('P') + p(*a)
bar = lambda x: i('ū')
hat = lambda x: f'<mover accent="true">{r(i(x))}<mo>^</mo></mover>'
eq = o('=')
F1c = sb(t('F1'), i('c'))
TPc, FPc, FNc = sb(t('TP'), i('c')), sb(t('FP'), i('c')), sb(t('FN'), i('c'))
Prc, Rcc = sb(t('Precision'), i('c')), sb(t('Recall'), i('c'))
xj = sb(i('x'), i('j'))
mu, s2 = sb(i('μ'), i('cj')), ssp(i('σ'), i('cj'), n('2'))
GS = lambda s: t('Gini') + p(s)
Sx = lambda k: sb(i('S'), i(k))
absS = lambda k: o('|') + (Sx(k) if k else i('S')) + o('|')

M = {
 'bayes': cP(i('c'), o('|'), i('x')) + eq + fr(cP(i('c')) + cP(i('x'), o('|'), i('c')), cP(i('x'))),
 'nblog': hat('y') + eq + ARGMAX() + o('[') + t('log') + cP(i('c')) + o('+') + SUM(i('j') + eq + n('1'), i('d'))
          + t('log') + cP(xj, o('|'), i('c')) + o(']'),
 'gauss': cP(xj, o('|'), i('c')) + eq + fr(n('1'), sq(n('2') + i('π') + s2))
          + t('exp') + p(o('−') + fr(sp(p(xj, o('−'), mu), n('2')), n('2') + s2)),
 'entropy': i('H') + p(i('S')) + eq + o('−') + SUM(i('c') + eq + n('1'), i('C')) + sb(i('p'), i('c'))
            + sb(t('log'), n('2')) + sb(i('p'), i('c')),
 'gini': GS(i('S')) + eq + n('1') + o('−') + SUM(i('c') + eq + n('1'), i('C')) + ssp(i('p'), i('c'), n('2')),
 'ig': t('IG') + p(i('S'), o(','), i('A')) + eq + i('H') + p(i('S')) + o('−') + SUM(i('v'))
       + fr(absS('v'), absS(None)) + i('H') + p(Sx('v')),
 'cart': o('Δ') + GS(i('j') + o(',') + i('t')) + eq + GS(i('S')) + o('−') + fr(absS('L'), absS(None)) + GS(Sx('L'))
         + o('−') + fr(absS('R'), absS(None)) + GS(Sx('R')),
 'rf': hat('y') + eq + ARGMAX() + fr(n('1'), i('B')) + SUM(i('b') + eq + n('1'), i('B'))
       + sb(f'<mover accent="true">{r(i("p"))}<mo>^</mo></mover>', i('b')) + p(i('c'), o('|'), i('x')),
 'precrec': Prc + eq + fr(TPc, TPc + o('+') + FPc) + o(',') + '<mspace width="2em"/>' + Rcc + eq + fr(TPc, TPc + o('+') + FNc),
 'f1c': F1c + eq + fr(n('2') + o('⋅') + Prc + o('⋅') + Rcc, Prc + o('+') + Rcc) + eq
        + fr(n('2') + TPc, n('2') + TPc + o('+') + FPc + o('+') + FNc),
 'acc': t('Accuracy') + eq + fr(n('1'), i('n')) + SUM(i('i') + eq + n('1'), i('n')) + i('𝕀')
        + p(sb(hat('y'), i('i')) + eq + sb(i('y'), i('i'))),
 'f1macro': sb(t('F1'), t('macro')) + eq + fr(n('1'), i('C')) + SUM(i('c') + eq + n('1'), i('C')) + F1c,
 'mcnemar': i('p') + eq + t('min') + p(n('1') + o(';') + n('2') + SUM(i('i') + eq + n('0'), t('min') + p(i('b'), o(','), i('c')))
            + binom(i('b') + o('+') + i('c'), i('i')) + sp(n('0,5'), i('b') + o('+') + i('c'))),
 'eta': sp(i('η'), n('2')) + eq + fr(SUM(i('c') + eq + n('1'), i('C')) + sb(i('n'), i('c')) + sp(p(sb(bar('u'), i('c')), o('−'), bar('u')), n('2')),
                                     SUM(i('i') + eq + n('1'), i('n')) + sp(p(sb(i('u'), i('i')), o('−'), bar('u')), n('2'))),
}

def omml(key):
    x = etree.fromstring(f'<math xmlns="{NS}" display="block">{r(M[key])}</math>')
    res = XSL(x).getroot()
    m = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
    om = res if res.tag == m + 'oMath' else res.find('.//' + m + 'oMath')
    for lp in om.iter(m + 'naryPr'):
        ll = lp.find(m + 'limLoc')
        if ll is None:
            ll = etree.SubElement(lp, m + 'limLoc')
        ll.set(m + 'val', 'subSup')
    return om
