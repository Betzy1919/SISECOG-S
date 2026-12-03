# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"ay-W-aYQK))C-K{C0vt#&RPThHwQjRuB5FUC9}tVp|)OAXMy&p)|u;aEHD8_j)GUq%E>O=&VT~6CGK=i?0}$pU!Kjdsc=tx;h&9a=^_72D*u3UXxtOs2e~cIZ^yLdH05Sz<{!`MIiATV?kiY%UR+|CjU@<gxuDdvZnK<VZ9caMw?A@n!xNysMOnbJ>X7UXz~@2%$7pszkO{d`D~H-_))H$W#y_R$AzOQvh}D|;L%VjI$XN=a9&1K;Q1qO_Y=e=-deo`Uz{xN!80Hc0Od8Mk3={71DHK2i$XuESGsp+dQSrRe2<$Q4+9Zh`LL?FFJ8!kvwEY`erS>yd$(-%%LOvfO`o$|sT!+0xDk3PVA(%hHaGiF@``4HYU;7PT<GmOy>c7aHJNi3H;zgpk+#A4OHRS7v?hv+HSm#iW8h@Jyz?JUiWNL^Az}(!y_9BkhbEW@ptf-c*PJ5e9f`#FA26Rxdi>}Ai>$LmhE+-A!`;%s@tgQOxxAqK-tnb<?b3si-fL~#{E+r6S&5Or=r)!NmqjWQ5!t>SSuyvhTuoCe=BSb35S)H8{y{;Me@>P&hrnVJg(f7QGPO_x`@qfad8QMFah0Y9B)qkKV{L#$FgNaVQFV?q)^sT*}AwwjadP5;VrCZ&<P|w8Vnz@~k%FpRc8%vhC`TI#U4M?MI&5ZpI3@bJf_xVo1XZvvBo_PMki1&`nnuS0&&E}@akN#x!nJuQl4(57DBC0{cCb#$E$hh2%SmSy_-=tF9J(UE`$3H(ZY9a#wa#0QEkrF*UAEsk$OOldeZd~}f{ujOdH^VfC!T<0Jw3)Yi-7Sv1uk7hAzEg>4f&$l_<Ay`07ita@o&+ZVbz^UHB#osJ-wqB?kjdfWC^Ia_2()NVO@9@vs7g~&5ql<>SV$r9r)H{YKYcXID0hl!SB%V`PPt&W;Jh4WfR!nB2-ez#2r21tJo2x17T?ls?Ckp2bQl4&(iIGO5<fxk"
__salt__ = b"qNYA}3Nj-+rRVQs_H*0n"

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
