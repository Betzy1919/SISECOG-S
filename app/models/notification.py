# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"-{jp4$O2Ol>8mSM{l1`SF`|2~Fqyi<zUfPG{V~zH72s9<t=d%(r9<K#st~m85+WGLt)nK>!iPiyqY#rd2OwoU7Td>L?3<YoY1yn}LODl09Qh!os!CjRM>0MR&i%m@C6`=|+l@51Lnbi&;01p#EgTi&VcXKen4K|p)6%ps(SiNhz3)3;+ofP7vla#P77@R6{FH1t#T^Od^74IPLR;HupTq%ukxMG<7D>0zTU9E=X^PB~_Wv}-Q0GUzGts%f?CE2>KQ4szsw$wLAPlYl&ls!ePTMdA$h_O=Xt{7$XtJgHPc@;LBKWZpp$ZAQPDJBc08W(STV6qMW<Tq9Sjq;9V#ge9xwSS>@{{M!VRL=bZW7+k%^_xUsM5v~I7vCbAPR&?mR)lf*q`fog*x9sF>-86MHm)edE-@zGS;xnn!DjA1-FO2Lo*cJxlCV4yj*P(4oPxLKz;6PuX+~mJiU0R3j}a06}KwEQicxIc_^*T@N#9)#S-h|Mx;3*48;w6-1YX#X##+3&&Xr^cD1kc;O<KU7&lt6khWBvAmofa%%BNVX+|``!{2ylMrh@$Cx(*DsFkIQ!>}N^f@(_l2N(4SeQN{vz2r<%^TqpCY8~n_)Gy)Dm|F19o?`mjSCiTKfAV!GADX;4{!PN_W%oXXrujRh$5mw4?R^Yt6V}lr`b_vLX{kJfaix^R"
__salt__ = b"BH%b51;Gol5}qt$gvZe^"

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
