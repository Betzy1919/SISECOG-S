# -*- coding: utf-8 -*-
# ==============================================================================
# SISECOG - SISTEMA INTEGRAL DE SEGUIMIENTO Y CONTROL DE GESTIÓN
# ARCHIVO DE LÓGICA DE NEGOCIO PROTEGIDO Y CIFRADO MULTICAPA.
# ARQUITECTURA Y DESARROLLO DE SISTEMAS: BETZABETH VILORIA (@Betzy1919)
# PROPIEDAD INTELECTUAL REGISTRADA. QUEDA PROHIBIDA SU INGENIERÍA INVERSA O COPIA.
# ==============================================================================
import base64 as _b, zlib as _z, hashlib as _h

__payload__ = b"yjUmTB49(Z^S(&#H8+>=1XXya_ajXSwh2*La((Xw;9HB_X46+5-4LDwgD`VAXw5IWZx>O5NO9d|f9`|OEXnLR38r7I(a+_O!L2z}dY$%E-9s`9e^&31j6C+k9RbCu(sD!bIPsC!){*E9BGQmCcA5)s`KolVlpR~b-E!ktG}++#1=SjF6k}SMp%G_0tR>z&BXVgIcP|3SMJ@@@>6kF{Rt<hdYOSYf+G$h4$kW%oy^n~WkU;ywVe_#dV01_)j{{GRvDbdH+}qI>t%E_nprpV<^;d>66Zl9V$*rpGa%lj`g*Ltez<|O_%9kUPQYkT^PyxhhFt2#bPo4r$n4NqYE=Zk2m=*iDA<Bo59=O56(qt|=^h&vjm-`Gjk2~mD_H94dx^Uca!_=x?dB%yR+LM28J|SxJqad<-jB4ABKoG5mDhuu9r!bII>ZMbXs^V0Kqw}-JAY@Do4(=w&G}psnFBRC^Ax$q-m6A>Llw0Kk>8^7_w6N08^z$W%MFgO(i&%?CQwZ8*wyWHznHCk~86Z{4{p@BC8T|y>eEHv%S~;RhE8(;0(0wZbQt`>@V^Zok?qdR!F?eUfj1XxG&VN3=;A>!~vLBbIBx^3Xweg(Rf%k;;fPQv9i(1r?fjSt#ALc8^sC4RVWh8u<w{KC(e^0GNy0*^Z49uJ!d8W|ia>?2}Dhz*WG5VdU*zxMfI|?+%)Ewi`bc@7&8rG36_%~w2niR~rd}EOqopI~3Bg$;-*dGWkd%{g5@m1ZG+l<gULrMhQc{N?+s8;Me<=;o)0p5KZ%qE#D1P%9cfBH*)MM$WIvp%rk-)mC--HdcS4E_6@^pUr(q$u4+;e$0=Q7<T?7@HTSPI4;yuH<?)8AcM&rFTW!$!4$;jU>%=_aVJDnu{W*f{Z>oB@#rV16*>k5reI6;*XY&j(;G=p&`WaN)*4ZSSLfW!}%$qw|V2smBqx*gGe~>JYF?J9B-f@;;1KeaiqE-Bvo14k|3AwwahE_pBH35P@byFiXdUCEM+`m!p0ye>`xWEs_g_{_fR!E5&C-GXy|+OzDoOI6zgK5$R((T+!vyVe1q@k3w?95fQ?grWs8`eT-a`bn;-Ll`j@u$GK_YF6{sZc#-Yx=?ofuCwvjQe$+K#-;S}_q_Wh#kPSRApL!MkFP>H+YxW@0#C4T$J_gn~dhzaba%<lFr&AqXW$U=vS)R?ZHATbS0JaH|A-)b-|ZiDy%_C54o7RZ+sqP1|U7=om-HHw4cEIvB&^gcZBw!xyk7XQu(@F*WG<MIcZnIGS0!ye7w)owm0?t{*P0{Jf)#op5RT`e<~Y2HU&aO#t^XIUIh8uO}W6iLuplA!nm*&PsT+cCjj%F5Y;KDB1|u6v+DLFIs;G>!%r<F}q$uuZwWf#YZJwfzn8FmWIrtg4x>aD*%YQH+sFnq1>M{kFkyrhjpm=idCUsjE|?;$LUg#wxgKiy+TCfOTZFYP#@4&jQqeLJiY~{4@*?hQj-&H@W97vxMxbByBp%mBonz2Z9?ygAiMg^(XrxmDiIy3UJjw%S&5725lNCye`u<!NT8<*@z1cay?+KU#zu3RWiW)tssp>HL77i=t0it{zMKh;*Q!fH*F5`1dUbZOaq5MMJB<?dFt|&bf9@de`M<6g@l?|>-&GuT+S*8*n*HMi#pnDzX;~bCTmswCTQTywDS}?!W%9bB=R>Uc`7|+_%d@8tmP;QVw-tZ+-Up@S5;79y|SSiUn{zad-@O@eds#_a({r)1N+Q);>ekJ_T?y<vWkCguve<$H&db>23DWE&H6f3XNO!`mXSB$)6WXf)xxx|qoN`;;B{1U_;I;6aD+*K@I@2Y_a=e=GQd&*p{@$jm{%3`W+)4fsg9}c{r<~PKtG?Eru%1zG#Fmz)4Hm%3xLd~Xr@2~GlEo@8m-Mqx#N)9U@pli%Zi*@j<wPwe(id*K<D5L(Q$i~1HO2ES7n>k8lsb6b$lzyQC^al%p&~ZhrYztNwn_ODT|TUek%l0!xGAVV543?MzY!jEocCt-YDh1L&J28T--ZB4zS$f^VU8)(~NT`XRY|=bu`X{zI{xmi$1sImxf3ujjgz%$=g)?uwgtB{<JL}k^0NCyxyLwyUgEV6IC&+w6?ET(J!BBEo`0Qtx~_}9ux_g8GpTIw65>xL7^JVxSnmUBiEi1fM-G_;WVEAF9F{P@LpBBr=;g4K0jO61Sf%f`^R7{tx^BzJn<5#-Jq7f8y7d=N3d39g2>?Ubk>%B4Q^nl+*rT>f}sz?db`%PrOc3HJl5ABV^4S3i^T"
__salt__ = b"m2<~#Dh^oc?QLG6mO1OT"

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
