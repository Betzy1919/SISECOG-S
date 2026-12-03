# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"z;$s6b#eR*B2)QM@R+@%Qv+;vO`T03-R9Bv?qltDZsECfkl_OJ@!5351B@9}3eA47WZvwHqYaw@WZGsnqt#QiXmr!$lrd#K>I(P9^T}u%&Oz7D?Q}LWs$d8g=gL9N7S4<OosVgW0igyjH5LLdrS%k^rW!ulrduwL-Yo{Jyxp`WrumGpw>I7RT%wlAHIHQ6IK}_VvnTqzQ2x@75{Fe0$b0{<thI_8BOiTfhGs1D;qb2UAv6lTC`k|PVAGDYi@X)S)rWosZlgbNT=BzmMohBhB>EuT`q1h2PV4_<vOfuey$6f>h<1takd-HsS7{QX?9IK!BU6;=P=)o3f)-|`yAZA6ZF2B%tE1l&Mp!UpSd{mgLIEe|{Ewr#eKR7zC*JZ7ChbdBqgT2W4{xmLYm_rxnFS>Qw5^TvVI{8)C_#0UQpTj7s6Ssaz9ple4<()=2v}JC{x{<a;5Y_vdaV#VD2?F!n9<V8-%zkj%nEF=PVDtbnPpv;*PD%s{M3lOzCt%6eEwbyObOR942o`KR&I(=Q(aDh){l9n01|oThLu21X<SnGC_<*bfHmQJ-4#EMf{79MZh}O!2fEvLz<pTY%n;(7oy|&o^*24uD8E<t&vTD;!A*_8OA;Cli7i}S-iIY|>|bX"
__salt__ = b"%~j%Lr_Rv{qEu~A8`E@0"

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
