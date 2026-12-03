# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"w@Ov3h5!X+W7<Ei9?Zn4#RtkPko*Bgd7!KQQ1i@-SmR+Q`L<x0aGI?kIeEfcH4C?QPva5y9;=ul<`@KaNTa(4<)<s)L1+7tw7!v|Liy2d<P7N~astMTDxCse{AL$R#lU^i&Uvp~KxlS?67uBZ)V?b$f!K|}I|0-J<VbfiY}#NpZDn9_B5@MnDw|(KLia<-n~kAgX0hJe=^0fCc;eh~0#)QC1FPk>f%!4LY#Cd&91+EJ%1=q*r@(qgy)tIPVsQ9o27rayTvJet>ec|yRm8pft8A}Egs&WLTARUi_5(S>8oy6De5?4rDJHGW>Zc{cdG45BF<-0gtY_8mVR;6AfL%rg8<PbJb|j-GX11HkUtzpRw8(|;Gg%NsSp`pBDhOsa(lgCGYZ=GT>Mg$YVBLgR%o1|IYO`Y}TkC)qW*?<BY$-1UYb}p*IQHGhc7kh`R~Izx=99(P)(oYB{gi){jgi4A*dA=1@w)12*#{+XGJ5*?m6AWhe|EoT*kw|fd_&-UJKVwS^P=(v2w+i&XMeh0tFQ-92+T@L&UJ{JVI%!hNCU*Yb<$p~hpBqb(2Tw_gDOxO_^2B&P(VZVz!EOel?ylsnO(A`jFA=jXl%UwjezBOF<(sLz&j8LcF}YWvllceMXAB^HrI+<oE2J<L?@}}K~vDtj+EZ(7(fHUd)<w{3=wWBisHT@`y{EGl$~k<!vuy<=eH{Se_#whuwBAHf-y8bVsx~7#z!Y~9VnG;3-Ywr8`=#c0@`Q04%6PMA>ES!sUIMfg@(E&@?RDWd%e-EUl7ey5NJ`fjQVAQPi~;6mdSdLWN`QLhCI7kvflyKI;e6$EG3psSrgqE1r(!Tw}R{dfIC-4tj-DiV&w6!HcLE+TZDAHz-T}OF4M7miU}_i>cpl3Zm09^V_esCqwdm#q<<&?n2mO)s#1GQ9i#&PL~CcbS<9ARegzT)jV)Q}h`3CUWkBOn3<-)a_9i`H_Wu(5vIRS}SBC;MxXcL-Gsogo%s}CM*}CiHLEs5luMsdr-Tp3m|6u*x<B&-aUhKyMv+CL8|2RDX<UJmA%y~7%(d$77>o+)zEZMOZE>}!x4ACEosenGhkO;Z-EmH7G5n{*b_Y7rC;r6ec=ql1VSzYKQsUAgu@5M6b37v!F8xAcrO{MzOMGHjoU$U__kVmu%#t0ro%f|Rozys#&5g^y(@Mao#tA3J71?xa!7-$SLD`YCW3=%o|L}8?ID*5ZB%Wr1T#J;cMJa*}Rw#T3Li_ob6D0O!MM5P(opKnMue_d#7noh#8+cf*-tu0a|m`Jd@{4a$w{C_*9Fkt8nUf%en>ibN2qphr>^j&py>|JJ}G=^zg(4jP9Dabx3^3~qh5O{&?QaAnn&cO`}T+4esGT)8c%F)|pmAS>!*{Xt|*v_vkLGVT<>|H0qHZ)`Uh_DM@^2OPP$EH4(+F}xm&kYQ}mW$C*63S5gRqL*$Y97t~RdK4kgkcN4-W(xN?N@ait0>)#9#!IT&d}n;L&hO%0KMnC)q8*+-&BMCM5C5vY?lyI-%m+Ju2o?3o^1Lo&k9)@I+-Cp_SXvn|0Fu<Via7|HaEgfQtbW0r;7TB;o%79wv!<nGS6z%?s5{H-QoNY_|gXx0sX29hXP*|HTbSvsHt&ZV+aIQv5WWN)g&@cMwU%k+OJNYY^b)z-bA7lSyr|KGqM0*2`Sl}5PB@hu`Y7RYW2FJ5|SlZb+^4TL|!Ro#2sENb-&a922Jy+_=XEr{>DfuseUVty8R6{`NWGR5cfDuT(~E4poKgfHni&q8aT+q3f((y>q;2syrE?T6`O05*&G}ShKR<LZW;s+w(pLetb03kLMI68Z!<pjlXN|qSI`HCBL~k5B!{4<5~=1ft45n43ziPD4^eS83NzzUgpkQG!^Z@iY(=KSbIT_kIf>3uz+a3#=y#qxu>%9mjOSoAdhrVOA%(h5ne&mlcP=_6T=xpDpc%seOQ1=TN@S^)3>3Yfx5FM2`!mY8fqZ#RFWtJv=kcNVy@sjLnz3j^{N9W7EP@-VIzKD8ZpzXOhU5N~i~>`X#-yMvL<C)hi`2CBbc_ad08mWfc~9~~CA)rip3}VI+(9v3UvaCrp}Y2kxgp>;?2QKBOlip}2TO??p1AwfSDLqBLZ3=5E9S^TNQVH^(-N0k8+ikzn84XQ*2kgIm08nNIuas*n?plJqwMu18XcC&QrE~j7pBNc;HbWG!jpA&AGWVmxhtMoUV6`c&c<`AK<cZKTA-Kfg@^tImN5xb9RWN?*Jx@I;KW0n$5WL`A@AL9A~uv;gXTPxeo8AD5$~(lrT%0P>YeSVgk>5@<6!ML(}p)%x>9-IONdeJ5HC5iP|m)r)!?a<*-{qdtt}BXvT4wVhx6?wxeOq9!<q)a*$QI5FZjIfS!d(*S0ID%m@>5_>dpi+4xkTjYx4n8!)Efd?Ub+UAMu-lX6JyinH96EnB(;M5A*KSM^?RaL^2T5OBYJcRNf}BJYajS9)He{#b0SC*IN4A^!gGu)$GsanW`s@+=7F27p^SHqE1r)hHPD`X{VJbegUW^-qQ_5Gv3ZN!({Jd^)GP;gnWg<GJ~OIeZ+jpt*?O7O>MroTl{4guRC0~mu@ZV8gBh>p@lO~=Wq^E--nb$-rfsVz3jr?e~Rh!?+aON!}3f^+Se=q2=`?D6p)#!DOhsl3tSTRbi<L0WlU*({bDtF8!<(8nagcOcMSn@n^@gd`Fe<hN1nO12#_w9i~0@qxgIANX$cuOwb|8<#9(4Loo70TbeFMf`x@d-Xk0>S1jzuJ&uaUcZZh+gz{KZ7O?ZWwDQukFZN7tMR{y{oO%LuRF;iSZi#=`z%%gVb#=(00gxHYd-1R+rk2R7H`c>+#gQ7ZOOr#HV@uL5Q-TR3#gwFQ@0Hj7c^AfcS0X_#PKuiN7m`5!UDy&6;uBBmt*(s5N;!HwaZmchn1IgW%L;t%KLq!|o=OtIcKWG2dOq`e7qCM9=pjOxec+_ag0brE&f1Cv?c;z*Tj6(k;4AKaD6<S^S!s_9Z0>OtqMKoIs?YC{=;jzO511P0YX*sCl2tn?WC7r*<-$sh#@vX3uFj+Uq@1NU88s&7Ucrr*K^k-eOqxzd470uQ;db;?Cnj05$G8lbuZap*7ZS{*oMbcGV`Sbi%r|Mb9icG8{=M{BR9BYqaxNUvYw^)FBE`~K}cZj&~n@k6q<!L<j?5bQyUf6t~M`?vVITm@N1(;EO5Q`kQ>Fy$<QFf-T9_S=a%?M6H#&l>GF~|zb2|QQF#JsOH5RU;@-!eZfuHrZWu+DrNA>e1jR<t%;C2EYua~PEYk94oQ@Kh)sJHO#6LfjBqALAPXwrUd)$seTwvkVDTB#G(9I9GXuIumqVB4#@Lq-|LYKBdv!x<H<=i&JH;Zgp&rs@n5m<L~_Re@YErr-0uRZ@-l1G~_P(lJ`ngd=PP7fYr&tJ~T;Ek&`RNL{^h=x_=D3RK9Xhj%NV;^OtLT`Jsw||1&%Gt+?Qv5l&*Z2&E0D)}e4TeIsL;!y%(f"
__salt__ = b"6M-T%@Vj|o>mf$+>drVA"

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
