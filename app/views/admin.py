# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"aD$qT?YpKL-=MDTW)IgE66hr{obXz{ASBIY&re$uyGXYAtKLBn<3gMDSnVbWYNhbGyoc^Wr3DB{y{&f+idqc6dCX#cMu6fR>oZ3GzJGd{BZ+jma-tZ|L=eq6GdZBgt-27m-{XpLjJt%*!l^mtsgRuwvsgAH9(7A4Y;j)JzhBFV%=mzn{D?ut$qK%)13<^!0;$7V^*DF3bFWaByd+R38}Iq<SyKD"
__salt__ = b"hi2@iiZc;n0&OrqCjb?z"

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
