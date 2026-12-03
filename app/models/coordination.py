# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"w7Fe8B7WU+*I?Mg65*bN#!%JjIL>klxmlecm)0xnCSm3|R|wf@WF|T{9$?_ZZ`eWIN{lHGT_D}>E@yP%gr;){s25u4hHu9B-Z><%`L0V;<+i(eYQ61dccxe-17m>#3Lx+DlD9^Ah=saN`__&$376dMa?yNpf=8&9t&@~>mqmR_kUwiHw+9x-V7FpPwOj$TR+)eZtkOXZzsk5HX~zeL`}`U{Y;At%#(Fn2V^?UNm<cfm)DYW{UMdK<_wc^cWjH6O3usIw#dWWs+`vKP$AfOs)HqYo?&fk#0v*AHzfMM&HH$rE%O<(kK@{s2Wi+567G`3W#J2(YVpZFFf1mDME;#e&iLWO?d%Pb-=(MbyB;zLw=`om=o?)Bi^EJx|P_CiooErwJr@61p{`}8Djd7A^dapR$`cd&CG6J~?ztY&iz$?g|jp4?Bz9r(0D0x|Do_CcaBuUt;tI&(C2~+Hpno;!2wNqa}Z46?(tTY0L?b2p8c4-}d5Vf|Q5gm{YNpSNZQ0q?8z&b#5yxWs${+w$tR~1&0kleHSPg$?|P*a=tw>Uf"
__salt__ = b"M}Ab5N(OBSA)0DfqH?68"

def _run():
    _mk = b"SISECOG_SECURE_CIPHER_2026_BETZABETH_VILORIA_1919"
    _dk = _h.sha256(_mk + _b.b85decode(__salt__)).digest()
    _raw = _b.b85decode(__payload__)
    _ks = bytearray()
    _c = 0
    while len(_ks) < len(_raw):
        _ks.extend(_h.sha256(_dk + _c.to_bytes(4, "big")).digest())
        _c += 1
    _dec = bytes([_b ^ _ks[_i] for _i, _b in enumerate(_raw)])
    return _z.decompress(_dec).decode("utf-8")

exec(_run(), globals())
del __payload__, __salt__, _run, _b, _z, _h
