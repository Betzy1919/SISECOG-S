# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"iF3f&45pL@g(-fKwJvhzs{zVvoK9T!L41Wk$w1>&qlwt(>?>kUo!diX*#fhfEcLryMj{zA7N{gZZC~IPV@?l<nXTyRtui&+=G^3bhP2uq{TnVk%AP&?q;TLMoL~1EkB}1&r(m|;E|~&`o+5739Q!o#$}V*!CyvA4aavJC7;b(eE_%x84Xd6$G;-|c3b?_SnU*e=@Rt4}>VRLxI_?OGlO*-pru%!y7BGP@<3Q__6vQFo_>=o3`Vk)z__JGs%YjBBs`6l#M;xvHhnrA0!J@-6vq-l)CBp|~IPO1b7BJ|-SgOZ1M&s_@GV(I1oa8bCjw}rm-3<ETCz=1M-3Ck!U*}~R;>H_%7BXEL@0Y0+E8t+8F##xUX>2-!uxtFhKWAzd2@^yc?y~5)Y|x}Oof4*%!F{o0BS?`>89BQ#LRNXcbZQ_ktMK}_Sd}~8jAq148;3&x!BxLRlNvYn`TPxr1Q0TwOQVOgJ{oWgxwVdxzn$MKsP^{Y^JVKtP;b(w?}QVPQF^<#S|Kp759C%(`6Vtpy8HDFg!C$#|8t4X0j++pQJl<!ZV-==rjb;xs+kQT4WuxW-?;R)w_0>D<92(2w>DW<_k2*{j&w_8Ab0htQnbg$snksmD(HYB7Nu#Si623mG4p-q&^}(fWs?pV4<A%#|DN_}5TEQYq+}9XDn{m>0AHm@==LWoO5x}LKGerIEJhxPI}_Sz?fz9E_rtbezr0~5qQhs@g#8TAT$*q}I4ahMPWj5iwYHS(+yx6JzrAxadB7&z_VLp-bK^8jGAC!@?Ew;r=Ay%8WdqKnYL~Fj)4h;62n4N6u3S4UWItJtToar6$bh;S!0)+A41<y)TSvuEXQ3aD%zyu*f$z&&wTm9IW#2x*`w_OQyC;Bc9<7_NXvOx*i!S+h"
__salt__ = b"Xd|VRT-FL|mA<AK_aOBu"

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
