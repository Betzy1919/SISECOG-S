# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"n+b^!D$V_Kg5*8>L4+N>^CPR^=|KzU@w`y*Kby0F46@D7)Hp)LUG5!sjM-e5;3-y-wR+mBFQ-HziilY0N2Zx(z67bT+DM1gQE*tuHN-dPT*SJT**=-gGxz|IPUr*sc^=5LbLmcgz+KZtXjFK%-QWU4f8@m|Ba%<L86oDL=bg&JS1Za=Fp3wCL_PFfMP3n?&fPcr9;vh~Oso4jPdmLZ1N7vi9tCg^8RsiG;!6n`Bfrswb)cuHTAuJRKL>HsJ|zE5i-@Mk)ByxqXjhWH&A8CG!FpBuZeynki=pCZ+<PY-`?yl@Plc25q=KX(ADaRljP#-k&L$2^X+7Iv>{Qo7DcnmVVrOm4z0Khb7kdpx`4G;Y8!M>XywCC-yVDD8^7-Jf!$gS}OX23{O{2aacC7~Uu%^B|#D?HYO+85k)a2|$hVYrJgy_=8yeJ8O6Di5GsGJ|ira@NV_V9Ab6JJKk{PCjlKT3?JW~PMQN48s({L5&@G#aEgQ<SoX^A*PD&sK?Y6_tC-F^u?lu0v`GVAvsnVLbUf7VG*Q`{G}Xo45W}KDR&HxFX(9(e$d)Yn0@r9%sbwoOW1QYO64C(UwVQp})LoF3(X%`{w6>ChI-!rot@@;iaS`VP0B6%NXXYF8cA+3|7<cnml<*eeW~l<79pCE|_*!{1NdXAZUOlkum~S-t$D=H5&fH_ZS1}LzVzn?~#Qha4v=!S(y$-sSz09A9y3xIdZ-2Xp2!U+TnbG7$=_>qLsNTAG7gG9ZVP*Pdi<Msdt}K;&&VUYnY6rM}MpZ&F;ZdKLU@cJV9s|uxCJFyBDOYOn2s1BiTr*liCu33EeHoLEzeu?Y!%PD}^EUezHE(1ENs1{ec=iX4OPGS?JD8LqZC`K<!39h>6-*u>hRV`fN~#EeQ!H0JB1#scFM0vn33BZ9$6=X6dK({_`(MXf}74UyFNrF`nD#RB2vX+>>~12@_49J41h^v4EM)4Hsqb$SFAij2g^D;#gi9E1Qxo`xuDf{I5lIR_;Tn*cy>Ea?!^P`WwVaIr0ToSh>ZpgLC{tH>h)ksE#eA&a<>VqI5*M*qK6$q*_7"
__salt__ = b"ungq<SU`zSq9g6uWn~2B"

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
