# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"+L6dMqlg@4W1mA9jLcGKF*2UI@roEfua%LLt+~D5_<=JDj52N;DH1hqnfDQwwzJqO=*}MgFFt*VNze81CUy>zR=P`owJ_@4U-v^g=Jsx+G=ccC<=6L74GVY&uSRs=?D-YVTc`cmXg0P{NdG^=F>y2>JqjuoscH<|{8bvFkOXER?2hKfvAb#vR%?8b+_{3H9l!@of7mWCXC7cm6|`@lc_?XZBU(?RSH0@}vwX7YjR0Hp<)(r>O9=4vI2Ob=jc6Q!(VliR6-h>QsaNTmvD!>D!suHo#g|Bg17>}~jk)4B!i}t%{FXnJS_A_4*T@j&L|IkioMi0XGI#N-;SzvpM=$+Ew@r3kwxZDbXpb(Q61npRn0*OaxFhO!{@$c+(!JT$veYwUWYd@knjKNA7Z3azXL;=$y;p=2QX`0YLxXMF4%fBrzn26nvl(xi6Od@lSdlHqKnB82o{ESSa^&Vduin2fMAdw9Mm8v}r(Rd}tXTL&uqw?f1@Vd!V0qo<Jc>pj<YEQXKisjI8`c$-<xmFI?K7T~W)6?BPsgYl{Jlqok!qsq0$iIL+omU>-XLR0CGM?+8v9>%Uf%4iOMEEzfConq40#d&`AX~;P+JcrdJu_6drTzMic&dawt(u8XYCi=cryo!8xjM}XoyT@dBRiuD;CW<c#aJN;9`Z~MO=xBmI?QB0d_cY><)l<$=eDjZB9T$b<~5$4Hi4ni+t7Oz8rf?oWb1y;DH6gl`Wj23q^gQS5Z)<L{t0Zr4=q>=MG0(&T*oJ4qk&>nLVWU2>p(DpQ@yT_#ARYmR6A+d>ZSFZ^*E2p9Bo48}D-$DOdEKfpQM^nrfqFnIoX<&5snBW>h22&w&8l%q<exJ$~;2P8?J`m8uMymE6FJ$FOdP=^<@j1-s}`YyoY5R!L7JR+>)1Gn}zNk=cC!ge~>3cca0Y@v>_mLA;>JF$i*CzGo7IcFw?AqWVcykU{RpRk6mCwhQMR!Q(<dmJJMdmwFofV{HXR{;u=WDe4_9@$AgwT!99lW~aPc%uGen%U8U=Y*sroPANG?6xQy%txt)Dh0p+Z{DbK#?2vd;n)Um^nLjwfK?v}~xW+9Z_s@+_%|nN$2qTNIjkFBU^j3Q?V&?KiRMzrpiA6?m%0)yg8y>Tb7kaZ4v2~1+K!4cmL$+*L^)4@7)~$1{1omf$zUZ!_R>OzTIqCna3~Fj}JcK**u)83YN3J&PJyqME(grjXj@dtlJ%bTGfsU0F|1?4c-e<xK&SUP*CTx7-xSJyrHyzzi&wX1@YsFIySSJ_A^V$A<anyZxnC>@~!mGIeI^an7i!JTrHmtfm5RC;wW#!OPj)Qnk2_`A~ZHBz>pz8m0|8d87r97=iF}L{LR+q5&@^l*q`l-m^`fw$uW<Yt5jCOiMllue|iGEj{fsQdcWb0NXzswtKUyaNv%kkSH<w(2rM)W*qvu{{~RN0AX70W#He4o;ZvKSE$uOv-^XU2D2C2MNMghXf!JCqmwNz&_V^&+LqL0&DR5!Hv7POS};%-tIHZHizOf68!q2*I)7E)u;HZmv62p=9l`pd}W>&Tb8Z*1*2YyBq?TAMgF&UVpA2vZF&;y4`BS58^0Ta}o^|6VXn#(uE2^&PCI@BcLt+i|5&h5sB~-&_K3FU33V>3@O=EOKL$ml=w$2Xj+o#zp&DtxhYdqOL(+YRLwXFNkH3X_2ZXanc%uX==dfx&nMsQQV4JLpN-&4s{lsFAmACs-WbTX)${m3F^dJCE#;=M<Rlb&>VT{Hsj}~CR;u{lGmaBX!!UH#K;o%+dCejYB)TgJZq^k@?n_j{RVO%!z`+g_BKmsmlUnY&e#ilFE^YLZcQ+K6Tf)sLi@tSXh0A?b6y&$w)LdNVr-`9#4AiEOAc0U-G;!?-<kx3lMI__37;3>DkheVy*~nI-vOxo@UskjKrDe+Q0cz4_*yPfcgV<%|^BzhqC=4(>w#_6D1mAvK`VI9&oC!GcGF`~5{~V5$`+Q&=-yyIAuR3C^K_4C1Xu=Qgsh2UbiQnrK0GBK2W<@Rl0SH~4)ZzlP6JDNKFkkKaJTdMKkp+td-nQ!yt%+bHF=%2EAQGc$8}I%$@|P_MBxboXpseKsS4qs$XSw}_G4Tccei+-Wrj0<`%+rm$=6z^4#+~|0bYci`wyx23Q-(dvb-tnZPp`P2)!VBhG6480BDA2zF+H#@xcGD#jr8K8*%k#|xbwAanU5PwdJ#z}!bumqI0GmWppOWJYV!X}gBv3f!nGj7kswkIr{C(Ly61wgU%dFn^~{rvH2hO}CGl=xr<VR_vH0=;+yS;%NwowD$ST>dLQd|We8tT#;!TNy2!2^}Q{J^mK^Bp%8sM@iZAdL}6fO@tN|6@`w{E%2R8KXOI4}z0oz_{>B+9*7zW52t#WJgd`I^!J@)lDUN6)XuIf`6{y9MSnQWojp8@p!z{~~_xTwqHWp#X{d?H`-VkuNnzqVJE&1>Ek;kauwVsAx)fLV3OOT$2|7PHr6D{4~H7E9IV?nPQ%%?w7+J&Op-9G<5k#?@h;v=c5;0S}Bi|d#nMEmFhYYiz<kMog2roB9Nhjn_3F<lZU|V#^mMOO^P^fD(T;1cxMUef@q%_?Sjwa?30dn=ypr%UJ55^ih>Tq+zpFf3!=^ZB;q&vUO;84R}9$2KF4dCsM4P(D=6tFT2&?)E(PRQa5T+kVg8Q44+bqZAsMC2=of{!-NYKA@A+xS>ZgTB-%5QH)D226e&6o?{ydgJIvC(Zd*l+_tYxpES*)l5ze@*YXxnw+FbGzn+ljqjjy31)syi?0^JDFmJAqAcjpI*m_8foDLj1A3LubbdprWtloM*F5n2ts}XS=9`F;&&w*upz8a!y{D0%uLBnADPA5>cX^m!uKZ75UraM?JXU8b(m!G`wbSW9B@ErAy<pGWgR6l&hF4RVj6+XOP$=^=octMJx%w3v8l+hY^Bq9Ijxu*`doS>Bp+f#W!e#3SMf#b9ut-TPAAs+deQ}TRj^*x#uCCA-mOP0c8285z#9)*7;y0gt=_G7Z{!#60s8RnS(q*I~mbAK^2R1_m8*X-+JRxWORG5#|0*N-g!5jvGH4x>VPvff}ZxY^Kk&cH)HIujW>uHy{X9ge?O?D4uM-sg}GGT38j%@7rq}1ij-|+FyKFjk;dBl{*2w8Ocpv2ikc5^!T!2}&QnM03XHn-Br6SS8X=lYwK$(yw9{syGzvh*xuh-<ot%Z+#{a%&cU}n?T$**PT~FvDFD&uD_GX^^8XA%C0I7iIICI+e;m#RT^Hq1w*>2gUYP$%s+bOO<ux4#rlhSp^sR<bT^q=pEU9%Ap8_yN1kBn0($JOn(<Z@o=XtzIs*m6){>3co+4MXvCyRxzcB_xTOJ#iqbQ8l!7I>*L8^C%2qL}6j4ZNkcf%D)6l>DKIic)DT=*0g!0Eva5HcPQHnNi>(hK7|xs@07)|brOSpK+fq-Ka!S1L_Skxt<qAyX^?*z`gWX+fFSd_`ELOW{l2fzq4BNKQqiLCAlGS;KCkiNz%?M?PLQ>do!<i!MBnn*w=3<}DODM0s~a7@Q<g<BE`^$%Dbz_Debzj(^otjCiQWqQ1V(AMe<6V=@*sMQZv}#;Kqsp`5ZNM7V(56IhG+p0hJ>LF12NLZOwyRNaW7D$RShtP^b$SQL^$eduT(rPpnA|w8%PGm?o`cXVc+Qc`56LB9OVZA+V@)D3Vi"
__salt__ = b"mJCCI{6|{FF@~vi+kB4i"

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
