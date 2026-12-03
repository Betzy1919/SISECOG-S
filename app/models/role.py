# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"dL#EEwAau+y2>p1>+Ia86Em42q1dpo$k|GlqP&Qqi?zEQzXhotB<N7rD4M_GPW&B?oz{G9-)sZ>FvSC#2{?BjW-?{>NMn8UEUe^%yCm1AxeNypL?Gfg_hkf>I^kd2fVn2(OvHua+X6ff&!O!3d<a<$FNF=;O)wb&r8b~v2wiJgO^+4{Eo_FdsMznQ{5aRS1xvoltqHk{Bz`dVO>yMY^YH5AU8~Lb9QS5AUm9_0+fMXsC;7_xSOqz~F}2~?LKOa^eGY-+!0<^j{wo7vEq+^_)dF$U=Utsz2#glt5Kjd_MCO%r(lDMVWe1PVm+4z5>HSRg=4fR)f0be~Pv3g&iP95%E{8>VB309a-qvfgGX+Q{QA7BGQ)Cr5zQr<&o8OE"
__salt__ = b"FpQi8uGe)_J{$xOe!m-f"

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
