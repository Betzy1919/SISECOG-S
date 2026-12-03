# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"m2KPpIHbBMxeyzqzna_TDC4=Y&vwo(G=!aEuk4Bm2V{up!6)(_acFVyqlp<wEPaJLH>LG-Cvh<ZAzZtE*X+E8J59#o@qXf7^ZxJ8XW)lgT}Kj$CBd4J{qrmNgsWiHyMz4KTT}a|PBJ}%9?_$HZne5K0ZyAddZ-%}ol)@7S7mx{+VKRvS+velLWs(D4!F!0U$mk{$-!WKed_40AKVPAYV;E<61BobVq#Xa6i<GWN=@oD6CQnI*BW&nOtakEjW#=+G*1KKW_77Up~l0;p_39JMVm%fhulH(JqY`?L29xm#eVN("
__salt__ = b"eXpvbR1ICgl<HuKQXBWc"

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
