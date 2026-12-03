# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"S><urj^HN7vOgj&$+mHV;tHxg<c(TvEj)eum~DM@$kZt_+-=&JA)$*~JoXOL|LvA8QwcIXklVpbYfgDiOl~!~y%`VeVN)~8-|8e4>3YsdA%S<tF{^Xfke6aiDx{CF!q3a6k??_`Vg48qLB~y(Kfm4`7+VyDwc$-VzSiQHE&51WOV{P`uX@gUeMvWE1|WlFj<9cA#HfzP7@7C>8apCex<eNio=#GG4<C0-puw-R{x||a!c$*LBFk}y21_NAy_8HDMaYV^QUsiKzYPj)picWTR~I&}!tV518a2aqE+x}|i66Ig44ZNpb)Mxp|5T2<rFb~R;-Q9dK>G`Kc6s~44EWT|_Nh-WdM~V+JPRJqwIxNMGp>%~r)rCU5fe?iaX-I*zw>#(X;&l*1*MF3_%>G1)&VrIKffVZS{@)x{q+diSXc#8-a8!%@*v<@+B$y$5RIheq`IC}N7{TjZ1J2PSutUTRQ~}fv=}0x8ymD~Z<PBlm`(G~ZVS@{x4f~3tqEOu?_(k-W~L08*o2^5`A#or*l5=X(^c73@En4*%VS%8^8Dt%of<7ThPSjTn@N@K5TuJn_Vyg8vwqDYOw5U+`xP}w2TU`;GG?CwBsYC^4BTT4T-8H46Y^Mo5|PokE}`)T3#`4=ZKEnsBDfM3Z}Fc_-9;xiE{#2tj@Or6MmGCxc}hSp=K?p=CD*q=Gxb_5Z@@Yyu5^Tj@=H5kq{aIHuj7;&Sy8n1g(g>qz0&eUqPAE31{42!2j%&Vv9XS9u8P_FDkFdDn(n1#v@5I)N`QF_Uw6h<Q?A23D8$lV5ldPdWN!E>AxHk04G_U^%~ZVJF<Sh4J?NU+-Q0Oly5oej1N$k9;1O3b((EpldP6dnYS435X*M1$X~MeF&VbCUvd^W(Q}l&qn-MZOxX`h6(9O04*Be_Xm0Z`#r^!Hx0WHjETf~noHQZuO4ro#^m$5N|G;<@VKT@vjGbmna{;y<^E($-z>+?FsQkQ8%SaQQptA)~O<cqEpb4+z7v(-&3+)&A&Q*g*|rA`kxC;@yxJey%a$X4qFu_fRj&3Y8d!JtRhLObjw2=wygH;S)_0ZUNC_-!QQMQCyg<}Q&TqWNG>{}e|Vd`~?n(cPpKPJN+bg|{011AQGvxi*PLIR-P~pMl2)aWfVic_KG|R*YP0j>FWE_I&ZkmkS?b1d{IVrQ1z5$@Yg}>%r0k494N+@=*v)(<)15<6+t$ka;(WI*oNO$5_f(YI5hXMz)3j(e%v@_jJi=^vv*Mg-<JG-LrCHZy#0G@u*3*3K|BrvII_AMZ&669nof)0$xSi3g*fb5_&y-*v8Uae-Aum<ix=&g-;EhsHjdKDi`ZRGa)z^X!}=jc|(q)+N%GeOh$>7p*qWD{-zh3ylCozl1j89P;(t2?}FDN0$B&yyO#99>wV=rYV4ikyYR&cm~B2|@ueW5{JUO>eSDwxU=nB1>_0ZmdRq5!pn>6S<$LmFMNJ(qT70tt>%J5Ns=1A4oEzN*T&yX0QoJ}hgvz^i^uNL0kI_6&3s7f<If9wipl4Tno0PY0jXYuG*61yQnQDO8_{9o(dO_PPv3pO&OpI!e1~$UBa@OX-<m_QxmlL9>wg+)?XKXiU7RiqYQvNDp+I=zS<jmRt{aEkPmgmwET+*WVw3Y0pTqSxn4L&^T;ZDe^DleR%s|`nFy{SQQWL4ySUnG3Uu7|PY)DEj=iBVq9n7xmPM(ACbq@ia|>N#X_-$|g$X%;t6@u(0BMF4I)_wa|L)DYk;$Rd1X^jh=KcJ|arvC2Pov_<Yi-t~1{3KsTelCgXs+)ggG&ZTeI7tTi?eIb?<J((RB8sA?FGCR+sAGWx4f1CppIa7B2*h6w}epBMjKm>tzL73&+v`^4+>|<p;>nN%^5#ABf5KI%(V#tD`vrljL`tYHO#-Fa-dr{*BjJ7UVdOe$T2*?%o?Gcz9W1UWY_HcpNO6s%hIZCpjjOBRQG|pliG_@U=p-DI#uBDO{?1{ATr*;<mCDO6)Ka!=k?ycGAWiGHkA8)3*hyjZgNHtQA5x(9`rzAR%1c{+Q=p1|RU#SzSGA_MvI%VZ^8WSR+<65%k%KkKH9Ch0I0ob7YYPHYMMfB#C(>r%3NHA2BmLa2-ocmb7c_CvWc5?axI94S^+`tAHKqW}12@-CIf(kzrgl2Tj9cMS9%2Qi9b_9|5ZuuZC^4+zE`Ts=~jIj)p`r^h@1@}Z|ZIkzF6P|w}_=?3V*xeC=5{P-CEXUk<$i2f|97UII*Ow;RejD;N@6sy<H>8JEGtu1Nbi9@yes#@Jt*0&Q;tFjgIWG2p5Y@1O*js^(Hgd<Qh-q-=2J6`SSZVqma-h>^469d_i}sJLq)TwKNQiug0v2OLw97N$EE97E5X$1?3;%}KK+l2h9ruNj6H@Pw5fX#VAgFc5IVoT_gpEpGstna5DnS4{U_dtA-C`15jlNDcV%7p8_#K!gPiuDT_WQVYgfE|6jSxfH3K>&@6UYL5*P;eSMXyy>X+q=@WCQ+8c>KZdTrG}%63;V%Lhcri7am$LWS7U}1U|g-SxTfiZ>L)e)DcVdHG-2d;_B0`%XV>4gdgbdl5OfH%)uuCNUg}?SW!!(Y$kUOlu`yaNoD1ALGxran+7=?x)q^S?<a-pziAZMkEDIig~-5St)WGodyN8Mk}W+034QXfU=yEJFa}{8k`k#2-=dOq%kq(sFJ<=8s+W|(X}v+pd95F*XL$tfex&>6NsiS-bF=b$S!Le;Gs^K_oGC0*R&5$T42X62%&1x;?a@;-zU~5I+Wpvmjkvzk0)Q{I<g7K%tC4{!QvtWI%aay(k|CZP>VE-T(Az*fP30D8FrOLy=O~YvFzL^FcXV7h`ah$M!?vNRgjH)6q_f;28%7uyTc`BWM!rk3E=^oNr2As6Wry!WLzoH5#yyIMX!aMbvj8p+BCQN=xvnh~Jr0+EW$OaT(8_vY7<3x*HmYHo!X89>Um6(cV=BBFns#Oiq=HdT7;ZXV{1<RLWrKKlQaNbpxcY*Qt(06Y;jxcGzT#J{u&IQ~$-&Be;)75kv46>$GMdHMKrXeXLn9;wI>mh=Pin~cswWrTAomr#Q0#M89x=n!)fjf40nvnQBVR2n2s|>1DVXmyY_;&49D2?E)|2CkCbpYUh^ZUXd~jI!?O*)rW^}fiKVRvuzAQ%_CeQTnr}ja}V5!OR3!baLTHoSdvboea+&7Erp3<?jQ3p#fw;SLNuVhn}<9#Eu%(u1A<tZ5Bwav#*i4y6dtugL?&Y!sCyK3}3<!-A|xkFP5$FT8sHN#&(liu?|I<vc$n_!;1l3fB!T7xS*z=bXh%~=2vU^Pj$i7|kl9&jqLd`0J4bx28)pd`BViy`1lU)l_|E^op?#eH;7a(m3gW07odh5<50bx9MKk{%bFV2smi^IMAUBoO?3sUPl6qeeQj<XUn&2e5WwFOOm^&=_c(Zs~|1V0NJYwjR}2XJqASIlnehWxSHS|84967u3O&ocVAvW6G$fuGJcAkEgF5JMSDA2G$g<U{HQsLGGtAH|-c1;YvOGHa{+76l#HVb7V(e0u6(WzG!Bm#qE$N=m;0UmQKQ%JSso?$snSWiI+-zZ7;xhPwlXYi${6cgR~44pyCesL^vQAfO;Nesp#Rega%~nAAdg}SAcMpfv5GAifBg4kh7d?CSM?89{Ty3dt6J6X`y#x+2w`#gB$4qdg%qUcE3su|NAK=#kcQ9b|Q@}W;zaptJ2>yy_hnvDe!o5JeZHBB7c5G(6CDWgDOjm8%6w~oE#=~haBD_v%=@nqf74BqMRDk`$pRFA7DpT(v&}@c5_>X8ZZEk%u!_%VIa$G<dvXdxOaj3W^*E{Xbm$xxy?>3V1iOY_DyBCfP6=u>AvyUFG$1=I@*=)ULee_H*sT=53rq(dnbxM9BVKT^M2N&|752*5dN6BJ6B9vH;jA;%F`u-yMmw{x@?!04l;cP@qs*u{~#pNNX4qcW#-?ne!-6G0&Jl"
__salt__ = b"i?kN)WLxO6x=GY-%u)|l"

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
