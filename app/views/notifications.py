# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"{UzFSl=wFw(TGHed_8|1Z_bevXC%Jdzv?jw22Pg9*IH<<{)>dl>Ns-g?AS?`L`e|~XFyBfJ0jpV)VyLr#j2A(vIKO!B;2{Q*L+$vLfV%#biEC}XAqo~u>gG11mC$M>j1<lP_ZY?gG*rcC6jzCL)hvXIitC<Kg5z04+oq|;?2?nVz>bL0!Gv1`AhF#pxWrT8WK7i_+;s@SmOF@s@qc<S0b3_Ad*VjqWDAItswDENDIwip9_qCCpGAH763}`b6^c$pNRaDoL~H4>{d;~+JT#<MuPA<Afr>*D4Kkv+>R+b(oE`yU7G;<W3wrp(kYmGsB8`bcNx5PyfQt=RVara_9*`m!T{o}{9MZbWZA&w_1?30+$Y0zoZ_RJsx~9fQl{$V4z*eWv$2N5*vqg|=Z~PbBF{Sw(xdD}xaeAo+K1Z9)t;?`FZj3z4HNxI<Kcl&iWpTM1sE~Vmoaq)UK(;U{j<9;3DYs|y|t@hrs&Wh!h#taSvSe9um5n@ma_hwp0;r{GVhd3og^jouZRC>vgMLJpX9MD`piBn7v#gmDMlnaVCnWuz$9ZNs2HmFpyX+AJH3%2o!O!o7$jj#AQ>vIWjK-WZB6D-6jUglg33PX+JXMT?{_J%`l?f_RylDgGDm|+Zc26upOk6VlQVAe!Gz>b{imR3S05=U8Qpk1&cJ4JqA?To?^rSvoqe;FitB!33lr<lgaz3WK~tmvhg}em4QLa_Ju7m%!=)2JD@1KbpIrV$nikTG^MQI%S)nKUR!tJ5Dql4w5h8%e@mW6L324t)DW>{1IGhvfcf}DPEXC_job8ev#={7nqruMnA6|OigZbgmXfwF(YUEM0J3FEh8144cn7U0CFk7MqbzkJylg%A3ys)uWgXYtUt=$2*#Lrjr;*`Kn4kXCFiA*5TpD~^Rfz?>0i6;z&Bf++f`Mt(V&&r{`_lm{1S+c~d`^LK-cHC$6nT;&az1s)P=R>luJ*;FyLi1V!o<ZeE0y?z#p@cB2{Oyn8CesMbY=$5@(!KznqpvMOny;oBD3NtelG_s60YR8zxg>_&+2)0FE<LZvU;0$+Nn^M&pqrJm^2#8DXR*{pc~kI!Uy3GeAzE+mF~13_"
__salt__ = b"5YX)g^QQ=?TF<o+{|qe4"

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
