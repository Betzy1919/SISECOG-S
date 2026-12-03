# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"+^0QNNul>~&w$4**q7SvWXMF^t#+>~B_zoPm#|Vg_cF%4>#b()Pli3)LhSJlK$admJ3erxWS1mGqI$!eo;k33ZI(+$Dx&JLSr_!z<IYeU?&!tLFiOLF2p+UjN`SbLF3}(ux;kklFdn;WIH2$3_^b6cTGo++gjjvKU(YcNf~aP23|xOCm$_znOp_V5j5lCsVOPJ=a)Ao$q%$kIUfF-gbX5vm0+!!2t}(ki*FOe;F~Z?*U9#?c?FkSO^~dj|9xbPmtE}$XIgVz*9Qs;jX5;tiQQLA#pi1FB{%+?$bYOUMKcKPx6!hogASQ%q2Zul}VHpl3_$UHuI1{doT0QCsgTT!3_Ib%`C;9-_icb3CRD|E>S=2m<mAsX_ae(ehD0GYeP9%ak^f9yHH-WmRnl-C0o=Awtm)n1hJcorU>>3D76(ND2>lE_9zm#h=38+(`WVX@MjH${5t<ba@ZzhvduWE4mI-~jk(PU-&Xkq&vbQ&(|0d@<l0;z;CryutU*(&wZSK7sZVl*qv`QG@H-id^wyG0I)T6uo{`ViR+R$V2OOwb9UFf+AOHE+m-qJ{n7X&JwPpWFc_Ub={{RQ9@>pC)vZ+0>~pG$b+3SMvb}{H-!t-!GLDwG((x#zl)f_g~KljDNzDR|wzT|1A8SNXYo1W%m9u@{b(C4D8jn_w40U#0s7&DVbTE@VIo62c|P9qIvsIbv}dAUR3zs;FJ<fqVLh8Cu3=?E-`2~`GZ?MYWwZ>Vvfuv|3ArxA2)vE6VDpQG!Ad89)9IokUIyM!E}dLFXXPkJ)<D(5`Co8igtz"
__salt__ = b"ceIn!_b~IA6^i{e6oO4+"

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
