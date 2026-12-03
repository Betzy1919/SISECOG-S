# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"wP-L_6mrjn2BG<j17rNKpgOLaJb*m9=T_n=`I(DYc}e|g=?XXE*`hjF?DCN9li-JmS&YrqZoRVa!!sUs5Lxp=D~jRy<qf+<C|$d>(Z1ZWboE{YQ+J&<Hv~J&KLbdCjvR;Z(zNfeqe{<Zn*GWGtGVuU3~BtX`(^f}Q%TxRcw%E%PfBc^4wAO#_Zy^>q6kpBnQxI^h3B_23msEh`!+-WLy(r8Jqh7>-*|BQ2o}=XPT#nNsy;_$9WbSPD!j)mFOGh8vr(PeFW3GExKHKjGwPc-;$14K%ysB@*|h(-rF-dt*JAKB6SW)MVxV~2S5M;vJX3rSIg}a~z2iiPjI7@bWNC&k53~&(0`08SS{ipOnpwXtY?Kxbt<?CNA~L<p%VQ?LsB@{?UAtdJ!6>V}=vAcU<J|#Zvj$>M4`B+3631&AB50<@4x2Zrq)7j`hRD_o%o+_T$a@ogH#qKF7Zz1pom2$pd6WcKeGxF2=*Y%$eG6v7&&n~#R{uLm5$T5Nn}HJ_%i6Ml^w}E0(*)|WDv@~_6dgAc=UKk!PedC{1JR6tyfig1w(qWC#+?HnGG6>T*OFDPaDU8j8PLc1^q!)|D^`cCR3oI;P%v+L?TuL#FNS@h%%n{JF5WL_Hl+IoRblzhrn5#cy*IRI0*ZJkbpcJAxy<b0)qHqEd3OfUSdCvX1o9DaLY7HDML63-THpXCZ15tMPlo!{;6M^ru{M?8>x9lt`nAQlWkIqh+-BJf1cPGhEYQxMMaJDaD+h)(jhbURW35aD1trZl-sJ&8g8OjzRqzES!n2A314M=#5A#@DI^S$gZFhxJ=A!60*&H#Y$1<mYMXW3BixqNJUXcG;#^djTHbZrJfG8#eA@hUYmBJ|VRR+YD;lg%V0JeMGj8+b`U}lm8*iVoCu!Xn!zSwKdjOUbyax`tlc-$gcK_b}r5*FgXaI`dT&J|52hjDH}6bNp3qP^DPi|2*=jK?r=)S~m|exvn<o;{<q$U%__u38d@RwPQBGTNu<2V})3oq^&Gwx1ns=x-8%fxQwfwWkdUi<<K~$l0Y@Xn>Vbaq7)SyncPgWLAw+*d^#f*<CFX*e`F9qPFl2nd_YlY@c>JgHEFVUd*gBqD~!IzeVq9VP&u%k7@=yKXXhgESgDAfh-bx&ZUAe2wr3S-Eq{Ec*uz;A$fOv%BQj<9M8mGH4;VZCvPm2|DJoSb`$C4z--6Qb;jh+z~14%sOdfBc)s!jmmOxOV9KI{vs%S4>ArHIh=?g(0{}Lk=NFneW2$;ZpL9WEuV%$=>@zj%+G1g~C3~7Mpai7erWI83A7uX)(kVtY%3|WWJRdY>h!d4Q1J2?}NHO*`1buyUhS*$k93(p~+@<-b=d4wNvZ#_*6hDa={muVk^(}TnVnAwe7C#0&r*m6>d!?e09Ll+B+-TuL008A-08b*<Uh0Th0W#flKi^vZonTdDE2@&msezi`5V12PEoxlsK2!UjqaoAJyke%~V@`(C34A3^eQs#<o_`@sMO1lt0B9ec3|08203W)*2CE0HH1$odI^D1^b$Q7C|C}9%a5L#0uOB>y2;^ynD<?f1!>?iBR`39oreLT`S#eC!i~R>fLpf$eE!{dXJw{zN_|nH-kCwCAaR@)-@a(NQut-gv;@h$NmP-(fSo7WmfZMhv@gGlP+BqT$opqZ=U%~NDFO)7xkzs$j*){J1g_?FU*L&LlU$PZNwJ>h?wFkPb&<WP%xx&RUO^#$xH2GV};NCAQ;vpwfr7DFx@+ECCOO~;7RTK)G=cq2r;9tkW<x+|lM|@7<#;C>P#t7t)xJ2xO*i2re!FdvZ8%cy%nM%z37qNWB0ZCEO4mC+`h0s}k^+1o5UN}7zEt02=1<=9L{+=~!d|b;Fr=AvFA!|e|&Ev%zr43dq#wD4^O5;2ED%}vRV%Z)3Q|DYDFlxPW2y85RY~mv9&!L1|ekteEevwKG5Ma=2E6D#2FvYEBu!xX{%-0s?OROL#t~rGTkl*Fa5E$6-D^GpNqw6x47Qh<DcR*T3?KbGev4FlIQOBtx^LbRf%-o_E`u~?r!8bJFMv{bh4LQ6aXp<V;(>{W#POEFW;e*ebO12*_Y=5OjIGD7Rxw1h`ANo<9AP2bIYN}MLwHzn&rJ{1-oO6y)c5nBR1A5rmyi*%Ce)t#}M%`OJz@V-*Y1>x_nW*lxWii#W<U5r%hd;0HM2CdqnNV=d2$i)^@L_lM-NAip7=u>~{L#|JhPdxAsCZ>#m0(dXv(wRwxUp8{O)FH+Zum)Qzw16a{W6?75b#YFA2Z(oBW^B&qZL>?*|L%d0ZEh?+Yc;Ku{pfiFhD8)dg}<OIj$zNYlEHS@9%qEUNEWgO<loR?8l;cjjL)Xm52@|p)=SYw0shY=xV7F)g_#KJ`%_hu?|t8XL%N>(m=ghpYt))%P-~ECx90G$XG{|GPJ-s^sxFi=&dRdWVp|gL`41o4CwfRXMYsyGxx^C$FQXz5J$;iN#rlY+v9XmrIv_oV!-6<vc{v)*F*^hvb6OsQ;wk871b?2?iUq1Xyx6D|6FRmz>$L$(|eU9_Ulejd~6~jX0!d&r$)|{#|ytYfK%IwLf%Ef#>7KU{y5DNZBKy~$BP7RC0S8t_Lo0D#hI@<!|U*ve=b^qD@faB;QErWt?J&l1!8Sb!@@!B4T44DSOxX^0~l&|44iF&A6e-8N~oYzJ=PO!AN~BuKc_yx0uZ9P-f}zDG3a`nBVQ6(%_-E?@Uhx;c5dj5zj~E+-M53&tVeaLoF0FDD*+kQ8Mag}&1i5*L@*XQe3N)_l%~+MOnF|JOl8V*wKp?C*phOs#F|R(OzuQodYGfc-LSerGB7h5Hq5p"
__salt__ = b"!OK@fC;<KUYJUx7@Z5M`"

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
