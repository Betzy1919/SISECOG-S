# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"cI2C!7_ib#buH1MVx<RE2*BH<t)R&#>UN3pNESf8oz2Cg>Gq93D4VhUoxP&pl;fx}B5i;m2NG8>)Gr4<v!IH1of4e+Kva9(Kv0Bdd@)u(me{-)9A}C+v*%z=Oy6J((0KwW(3IUL<wtv4;~4+>8)|YB^I9VN#sGlpj6I7W9J|E3qf5^C!X1B&XhA0Ky2kO`)5;;ZhU2c71c4EIRWT-FB^)i%>AgtjCG?_Dlh3x^5!)kH8BP$Sf9tR3M{u&G#<wS@1smW!&oQ}=-5P<~|0I`)*BHluNw=yUR7|hURzv~~q=8_?K+ai;4OITva;W9PDfXynpB+kw9_KzOX<5B_xZYd=|Au0IUm5c7WV|E^*SBICDn@5qBMRX5?L9vSCTMdU;BpovDl^5KtU|P<Xf<v&<M1>i3yc-{?t9O_eJXTpK_vV*E%n~XV7^aIt~~{>OY6K)gS?jdzw^_yfxKtRYJqEO2`m!tNxsr4aW2{!i$zcCc2P*Nv$u)4>_Gmj|3bAqc`k?55ntrS0)-CTzf-9GVi2TJ6Rk0mUQ&5-4Z4yv$YUy?2+IIW0Ej~khITy!1a}a{etr2LrC4>I5LE!V0C>EWc*d4Ra3o3z0%8LP;jf2`+&ZYy7Hic4vBW{4U+?&d!3UP5gqgTQgVmV!Sl^P5Ve<e1MyrJ=Cnz42Hsg$0a?@af#0A>O8FPULRH#cUMvr2LHJ7s#Q1X0?(4qrS{v(``gM9y6EgnqzhkMf{(rPmT9K(0n2_}?I$m%Zbd2H{A`%Z!$4pMi)z08zzdO^l-b%|cyNeA?ClLX{@Tr6&p9V|kAD<|Kv69F?zd*Ev+p#Iz-y*Sc>p6JcXG}SGrs^lFgxvBjZiANbga`{3Kx#V@4=vGkb`L6WeSxu|0#vxS+qQlPWSr%1J0h$m)%{PyC<+@@+;U6pi!-VIlZ81cVy<bLiG7p#+!*`q!|BnQG3*=`)g|rG~&jHKVA(O7Av|#~>;jUv-MqzU*;!7@F%3qZ4Ii>^~%ClZ1&z0vQ74aVJhP)5XBV;vGQaQLZ)O8`%R@Zhh#tllXPFx{fA{yehA<i(=TqBpM3n%-`PhtbDXr(K=v9WR28Uff>Wo0n*Xj-!asD>miiY<0^C@kLfqN$2ybsRfwyJl*r7mYnTTq9AwflpTu*O3r0Vkc3FT7c$TJINJ0X4r>T4jF%6L$l6uX#3U2tay0dpa3kqa>~LX3T9L17&JU8MS|L&vYw27Ze+;*@I~=4fT>c@Y%2jqH8H19#ec9l6!^0E>|OTA<ngF0yI`t*9N|{Dq4m2K{Dtd5T16%S{u`!+d2V<QWE6<)C%W2`MjQTDBVv3Wzx791<*e?xz-8g|Q+d^wUwlQBnkO}cq!$anvbTPQl-7kIQpHhbZ(62!@A|Fz1$%!8=}9NwD7pusP9L$p@P~LRPa@k{gSADyM#cNmNeHcjs5$Bky0ff7>Xixf$C`~X*(%?Qnw&~2sz?H2r7})CjM77!MXG%ej0)ibL`SZ)#l=&WSsf+rKoirQ5WmKvU8DIrmoAs0L$^;g1`wL1ww@|i>ppP?cu6J#v~g)?sT(RZL-~r-B#8@pWJ*m3LbdY+Fj>fcHY0d%;Ij(HZ)f(-styr`MfZA7EnIlwtKA~)wy3g>i8aC@@a-Pycfz~O*@61x;sy!As1ehWZ>F-w?rRTz`<_HEntE+`lVE<&l$%BI=|^{61yp!`_TO3d!qn_`kYo+CP&EY=eyo7XxHge?mahS+aov^Ji4@z!j;-66zZJ3>eo=~!Q8RvhOZI8#%ec8Z@4C?`TRYyvqZjXK+(GTE8Z#vJliwoKN%p@g#)u_DM$JdsIA{ZB++{F-mSD20UDPOAJ6xz{V&fq=n-GK%u}9txFxLD;DIB<8da7QBi}s4dEvZ7R6K77gN*~2eaWP&kR(uwL{bd*n#jK#l+!|Jm{*%jeS#aH!R{0NtX9MsE%rCxLw6qBuS&0#nw?i3R2X|E*P$=Kx^OpcX0HfDyRxD5)$7x+Fq65@db|!>F0a$!3xgd{IJ(OS2sC02SokE6StwJ7LLxr~@c07-I*2(wK;`RwMs^!bOwM(NhpYc*LKXBxbwPvjU&yCJN4SvA_ioJujiO>(uB6T~WkFG92RlBFny9^}EQv*O(k&iR22=9hO2&!pfbLGg$<=phCk|<nht?}8$4C$IOG*gwLfbK_S+dz<<t-#v2(aEYuLlcomV6eH8EH0rg7KcQUPQ9DgfD<A^=q6-%Ciq;#8~28^H{HBf?0uYvs?RpNuQqnik=<1Ut&TH_sg(}N(rnbZ0^Nc2fPhiPF{&v{_F%d7oiVK9vbW6nX9U>BTiJLx#|>Fwy|d-`oVH4JXDg0IrCEjPORXew&*@pkd#b^S<@W<dRXnBWid$!I8yjHU5bU5RI?ucu?IfV!a3ZKFJF>|oPmq^u!?Up=-i}L`e`bN440H6TvSr!*l@dCTj#>PbIJ)Q_*4c@T3wswEI=Ui#m9MK>hN|iua)iT-M9?u^7IENh1T8;SYlLT}BoRTC^);%gq%PF`u1D%3X)?6_fn>}ha2DPgh%n>uNQj^);$D;>$jTFaf;PDD35n3e_e~1*c!#GD-0PKxOc_Rx2ktPze|1-K0fa;Awov6>yNh5BHVrbjO_xH}5r6NB0%>@|%B?QFSif%8ei`{1<1o^WAM}E3OpG+b0ddy)palH7$?}kgwuq(N;sD)`+y$ql8s!?62m5=!Hq5dQ`@c&r;een>({hj@03~($A14uE;aG^UI73<z|8%6c1#dK81@r@sV>3HJEqe$JrWpdH`z=E=-uaC!@bw0aCc`APiq*O&kC5%82XDGdgRL*)HO!sX0T`FqpFTsNMi1@{5R6@hd_EX(DP3=M4tOiEYkhbbF$62#kU2j8ynh{pmrtxM;#f&)hm41hrM?m(5j#|kFojX;o|&%HkptTk$C1*SwN7;Icz;~bR(Zk+QhUNPMzan&gQnF_5KCB0lwc-pxH{w!1$0YD`nP%IPcZXamsER_`5)=Y8h<ee8dE9?;Xx`DKY(?ZdJPvr@E_>`PznxRJJDpk3$e@Jb0MI&E(|4&xH0w9z2S{}?|GhBA*U}|L(F^|YDP?bBvw6$5ivQGxnfo=5-0LLBtq4`tJ#D#s;iJiOWM#A)m50ZM55@6Q%f|UX4OC_>Y>C~QP3$C=8ZZ(`x}>{XUapyY4ABKEINur;f~;BiZt{eWq571<cmnYA9H*1s!;e=rH5r{R8QBKYF>#Hc&9Q+o~S2`_T%Rgc^CsV4zKbCOQ&*FTL0$;5>8z3&OSEs<%)1CE5Uq08V=asok;2&Q2-Z+Q2~vAr1vJr?&V%6Cn~ey*;#P~yJx`Ifi?pLmG@qW5jeknV2k1vkP)$^x8&vhv4jEPAAD_b?UtC~W!^n9t!gQpFKX;d4g(YT3eV4~0z_(nJo!d(G5VKEyZG#V-Bk2pT!`3<?{TVLL;9j;ZG1{_Z>O)-RloQOD!SzB-z?$TvEI#ey&mYgS6LyLG%G%;KBR6hUBr1oeU-vMA!Y-S$>_=WGVlp^Ph}!5Hw6k6c6<)IHG!|n{wB4EaG|aRpk(B{T|?>q{BYVBmYzSSrj^W-xXiRMbHkzQXJ4K}oltx"
__salt__ = b"PKqwqv$G_5$Lc<)wVgC5"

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
