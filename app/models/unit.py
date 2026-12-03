# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"4OitP6`-r%Anh0;clbI|?Y*(BM-wTYKpjg(t193-R(M89M2A2-If854Z7@0Q2>XxuO+lgfB64^9CMZsa&Qkg4sIkYJJK}+TF!+nhxF)bcozK;8cuB5;OS4}b)glWLfa6`NJ70F*Iwb-x+g@F|b144#g<P{}FYjb5s*Wb5qIlkW_O=fX*KDRCo^Po!w(q>EhEw|u_hlw+Wj*BfG9EgeZ3-2^NgB7E_R>_wu7nlV&JY{r$5JCv0N7!MX_dyc=Q&bcjOzCzy8)N3ikD9jIIyfa^ojtLXlYTX=}w)hx4pzFMolCIcDC+gs$j-88=>!TyqE~nwzq<cS)ojBqNH5NkAyZr5UdyqjE22kOs;o09k2n!yka(nr`U%G#%_3cTNgc1?Io9&gECSYa?h^R!9h4i$2Tjzu7UCC-R2-v=I1oP=Cz&>6EI;rKT(B|uP1$FTnV>)zPZ+QHK*o_@MdOAsxs{#r!S74G}ccjn^I5a5@0`+b_|W42OZyYb#CEQ8O<JW@hEvTK0}aShj6W^y&h$G9Y7sULt$Tr+)_`}>YjWB"
__salt__ = b"$Ha@ISoWG+wA<~Ovx+-J"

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
