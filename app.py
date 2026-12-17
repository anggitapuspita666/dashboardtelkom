import base64
import io
import zlib

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Resiko Saham TLKM", page_icon="📡", layout="wide")
NEW = tuple(int(x) for x in st.__version__.split(".")[:2]) >= (1, 50)
FULL = {"width": "stretch"} if NEW else {"use_container_width": True}

INK, VIOLET, PINK, ORANGE, CYAN = "#1E1650", "#6D3BF5", "#EC3E8C", "#FF9A3D", "#12B5CB"
SCALE = [[0, CYAN], [.4, VIOLET], [.7, PINK], [1, ORANGE]]

# Data TLKM berasal dari file Excel yang diberikan.
DATA = "c-n1!%dV}xj#Zy$*+=@~#JRMgK?8{%eHurAR8UAz;`Q-8BWvxyN>g*6IaaQYV>=_xfB3Ke_n&|M^Z)+m|N8SE|Hps(?|=T&zy7~J|NdY8_5b|y&wu&XfBCon`OkkxAASF5?H@G%blTsaKJ>%CE%{iZZ64oufh#clDTef8et+8RliLJfk6*kTQXt9yHfgj$7fAp3n*Y+fVw(O5jqeYwb?6WRNq*77dJl|!YkSd}Pl-J+eP(C6w6;+j+F}5XDA6#~^n(SsKI!&B;L38W>X}t99(_K*Ex+&=A9S+n*4N?&K&xvdhB%5PI(>iG#@3!*bF{W;%`h_p99~!NBY`@iwA)w%+t@h9dYr6(2zs<n`m+!?W18p437^vL!Tjz0RK5I{KDAi351qns)>#{YJIdiIQAS0laPu>TB)#Sy6&l8hr6~nI!$X86TGwsXTia3|0((q~$*fC{mMHz0>#16&aHaJ6Qn0z+t#6z{I$5>Jdaj4I2a^oZ1@>Ag`q5i_G#SP*0@!37m^|9dSg{7wIck%8KO2D@tI$6vmRVyR?S;S@3()4;7li`X+Oob7C{x%|6nZyV*Q&=y)E?jtjLr41d6W{zp*cEMt%A#^q(>Ve!z}B%QE!Am@?S!Fu239lA`VZJDP*nMK3uuzQkW!C+z~iZNu5+cTC9lK7%8|8<P@%vUAGc-q{dU?&Jro)!O$WRr}c)w^9;Cs)6NX}d}gNP!HVsvahoW>v#~^53SU*7z20qq&&23T7&Rxh2)YZ;M+3*37#bGhXf=y~H<U8n6sjE8div2?6CI8dqnm;+y<O_jbkvc4Kb_u>9!)*2JHpsc)h9LMvBex8?a2S}9Ub32T4}~_M6oi1vU^MfQmV(RN3GXm>7W9zr}pf%aY?aT#JeBFjYl!hXzc!a1F0ojtG1}^qjWyg?B9di*}(O|wshv~{Iu_6`xM-4#6Mg6V;urutDkFQZ7LANvZMzB8*I?MtpKib28gV099mU$_KTvo{MS3;X8y`il<losexDC+Wxa;exod3ubo=-L?kr|ypPI>+>X8R{o-VJbdCKQA$GTR0yC2nK6^8E{rMey1qbnoFIn>FJdBMS^5ljBnO<kJT778qt%2}myj&A(Z1`&WWem3;T&43iN?zD7U0$z3dK>6rG>5Mo^+?QIyO}Fz+kcVz7;OFk5D}ZD(ekvaMYfp<u)rG8P8UKbrPW`YxSPYHCwwxaVcW9hZD^>qaG{YGOaVN_<Wxc6rOQq-A0BmU#+^tuOK4PynEKv6#ACdj&_fK>z69PGbcb}9G);Z~jn`siX(#G;JKhd5~c`N6(f6%8X;`q!-+ps@j17(|>5AbAxrI3fI*w6nfAXS&g)04i}hdnXF>C_PBEHjI`z@AVVF9!B+(w({5dU2d1)2o51+CQ<v)&rc;6Ssy=T0`HI{SmuN&z@VOzEsVj7+yQ9oCB?X&T$$FO>fyQN+~qMPL|68sTsENyj=s0rq#9kh~u2HJIUMZAp(s(+*-Rrv*KfXVjK^|y+X62*L$cxg18O8-u8)Aq-HeWPR`mvVdc3|F$`NJzK+weu_dL3WXFD}q1LZGo@-h3(f2*L0kwt54BZ-eFGd`rY412)OfoE|A#TE`U7VEH)<)bx2eH(Q7>DN>mzw@w`>htr>Lp>lYNAmY*px2xSZzM_+O~7bMa#dC&18KjFH{a}FPu)dxKkVFqrCQByRCl67PKagv)X4g-i_8Y|2*a0J8-9=U|V7jv}`43qG0KYYn(o_6=*g{lW}GonQKB_lR<%_OGoa|uv=YUm6(P|qp@fV1diO|+q1=sBK#)eIJfwQX3`Qv6Vw~qnyYqsr<(1ahxsXQfyom#h~oBl&H-F2ljr+jFhyfEbfnm<E^q#=Sna(b9{Yn^QJ{Zh1I2LtR>P4gD+z#7pzKSiF4>JFuAXo-Q-q(v@nDnwR=V7JY;NmWqGYgzD*nDaxh&V{^7ph*w+L7#DHmc{kM-2di7S&?C48zYigRav2fyaRRuf6Au=W5SMd-39rHVh;pUE@L|D^%f(@tu#;^)3AYW}pPsJ7#MbSMDW^XJ+^_1lsK3jX(WTk0Bd97V5hqVqOQ47nU?_Y2Kt9@5Z`!2LMO<pZlCI8O^tnn)FNFu$?M{5(~+oMEmglRL|6HSqkWN%qgd(b1N9nG<mXLxi>Q$^WEIE8zIACe8eq_EX->Umwe&ix&#flW8l;9pG!xsM`FbxQ4im;^hLVV?DR{zc|*W|99#2l$|wbJW@mSxOlmVip-4j;CkAsgdV!;h4vwCJb}*C@UrT9f2PhBRPA8}WOX@k=FC6OSmgDK#0BjerPcI*1qDilG?D>tSaC;96l$H#MG)b-bG+P-uS&o4`emHw<by!Ucz_o6>7RV6Y-Zcc3xVvvcwt|Q@PG`>mL?!j#OC8K(O;m&ed5)hHZJq$64>0mQ?G*>Kfs+Wn@@={whLCkvbFb>3u<LIivp8)C<B0Md4X=v{_iPnBlbltFCRv$IeWF~##bFTo<38wb&qrUQ!i(2+R85{am%hp8*wx3idF4X!RZrS{^fhmtWZPlLaj~0sL8S=<q|eN*zlYD$vN1<>&nj$zKy--BM#KTLJFC5_k{LS-UNdt`lL29t5u4)m9?!pw$Souu4e@AlHzCk7K?ck4vmGpTAc`d8Ofr_gRsP2KVP64X)KH7s;}+mB_kCGWw3949rv>B$0g;Z*8aSY3=Jc0Km_?}CGn&`P{Z53{p-Z1RWIcYkeO}kuAHza&m&cHJncK6Q*Xd%iSu-@eHG84RW_Jf*K0DYk!@?q%i}r;kZ-3q+`6}WG3$+Le(F7)uVa60+xcFrUcc=*8}_$VaHDJ`b1SDffncp{aN+wC$^AYtuCc`Owy$3~{IqGbhFzwPvEh++%@muIu*(+3YQMrI^Yp$^v@C>t9mcGEYL9X1EP~vBIc}n;c|PT>$8k$h(8I!m{V1R48hqBi(H4Znw%KuYAajLLM;Qw|9y_DQ)i+ty&>10)(oi^MGA#9Ib!S9ee=4qU4v%#nT*fxs(=X4QMC%X4tp}H@WzcNv!R@T~8gaUYKheNXy$3`3-d_z`Yp4Xvds-C}r)!Bs0e8fe?zkQ@+Y#YdIDY2o?+Tl78rHfgL8$P!t=B6un#QpBFk-AAt`4>qO0<C5UWi-qD`#KrThpV?juqdtr#fcQZ@VA#Xb&96RE$>(6yIs=2S-t-ok97Ts7k`zuVm@coL`-Ea+EC2)9MfeIkq;fPTqBZIxWgY<H4=0_%={Gvedpn+<wl!a%5P8TsVRjT|2*Vx_x4Ydp3U-Sigz9Y`zC4?XxvEcLM#~*m`_6gf|p8;!JSn;h}vKVg2ruD2@}dKllsTyTuCV2%J&rGPE{!O=}|eYb+>G#&D7GAF`eLPnOAB6LB(zOFO>5fY`UwI;j5knMY)h%~|`_z?m8;AL2x4mUd!~#OXihk-Y>vqRVb+QQI1sh3+LL01mY-JFl&O@J${4_24+F^m;kkH_w8j2F2|Mcj9Ahk;w;lvXmMZ9Z8w%^Nh1DChzZ#xv&vx^N7*U2qfK46KK8Os(&^1{S?SK&?CmqK6ul322eL9$MwYNKUo~WN3?V?d2Ka-%k;D;tp~RgXMJrkic{2OdvFJa_lnN?Fr?C&tr3HGd0%|UJ_3;v#Zms+@}%9?k{Czxh7=XpV`aERQ%s92kakZYn^O>6o_5Wg4zw)%Ym_x-AlQ8Qn6&sd)QEcO-7pPzU^KvcjYh?t7!Ge=f)5S4A=K7vW3sirN-=2vW&MKV*_?gg1Ji3@)X3wt57uksgZbsh7auxrV0AaA3i!{AK#f1Qr-3tR4@E%GR*I>5KvJ7?W=?5AE3f+@={-zs&ODg64~b(nG@tgJ=)<Ax%`p$=o8ay?=Ls0*JfcsZZcQj#x-)^&O5hYzYh#afWBQ>K948yjgJWO5!yIxgRL`XT=+XaqgjyD-T0wg5VL@;G)-<fw@Mx+TOTc~^=5-z|TOBr{z1F~4?)nQC@WjW^z4S(nos8yH8(RHh4O7eDeDmB8jg!%=E;Ue<I;9^o=o>JKMkg4}>fg~L)mVRyl8zSQwA1Ri5+}~%##3zNgTNJKkyT33*hWeT8wlLlFp3ehkr(e^4}Lm*{FmtTj&EB}2R7hZv^{Y7P2`$D!bo?g80{)gKPEHk24k#6`>D!PWhj=}(_>kBJ~TGq_D##%V}Rx3d^PoZvfdfxo!#aQ*EwA+#OC|pTN_7~3U>H5%ep?I;zbLUp|RDX;zt-nAp60JiTnqf+4zg5fk$3XN2uqo6U$=(?Wf-Hl=nq>q8ZjR!L*(US<#RFt+8=JWEYF+?<K3YR>tU0KTg)xae|3uKStT_331$r5AAR6vSggHp3_xpq?y2+o@NRKKMqAd*T^8T8yDg@f7SW;vNNrzmHq%{N<Jk}zwOgb+TIlGxRBKI<zJ}3yGMIE(y|XA2>LO^!zaYGEN^CcpPl;e^F269K^TuHihD}f4_k4oD$izUoH{LP3St~;tsdX>#Hm01STV*v&?Cz0x|BNNcH%fYV*%(U_7OcDIqI{1`OyQo#bWI^!#XDFMf!)e(&B?6rA0ZTV8!YF{6_^dfckBTju{(qBkEKy)tlMf;QHS3I3VilI?fp-Q+$JoKoJ>p!TSk}eQUJlXgJoo=!Q-HSN&GSFDB;O<()13YH0LOtj#@fj=T1_I^h#|YzRBw@?vLNzZQx4_er*)AiBlmm8v1Lfo1Ln;s(y0uRnDn_M*KIx3c*s3)OET(Y1|G5Z#6ykJGLW>(t2(_C58U2iM};Ve^YGuH_gHGeGSif7&VFqZW+krgLrt=0C%Znw-S>eRbsOz!7t7#rCW~ns>hbl*n1NiQ<f6mpI7JoaoM^5g}{XE&6;7^@8tAe=CnJ>zRTO7v&jlMR}{qe;shTO8i&Kp|P;lHoq8f6oTI;t`adm&O3LyGud=lsbm9g3;yHz2#u|~UF*rjY*;kAmEljphl_>GUw%^??%PI2PoUA<hT6bma-#J^?AFodK_EQ~Z{<>EQX(}1M+~5kV*W`J9a6j!2j;YB;KRFa4CN(;3W%)n*VOL(qhco*Yps&ZrAK={ojD<elRlVA(Q)$s*csFIUw*jc*iq8A`?nF;LZsE@h}If`yN@vmfg^@+u52S4i+b{cO~t5g>NLlPk-WV#?OW@qTBKVY4*&3ObqnZ-Iq-C5#m~HB?G24jxo`fIsPcWXc_SMtI)LWHnNb1v5)DI9|2i^(6LEw!d#Blyaj`cj$Zl9(DvP!6Spx;xEq=W?JwH?b^1-o-N_1pLBc)32IM%ueu%CTrdFF=74&ECIj+$PEF~Q*(A9`8l8Nr?qz-=RWukpyXZYvHP4^UL%cWx7n?1n?w<J;Eb*^ao8#hBvBS!`dw%o_?;TolMPhGa43MGtOfF<-3}6R#~k_D0|eq2gN9R<mr-)E?lDUifvE>hn}?3j<IWm0|MUi!ZA4Nh2Q|<sjy;_zKwKDC`e`J#>QwUwj$rDm}8<4?^HbV9$j$ZT@Ig{Mdmz3UlBw+L<a^U8E0CBu9fQV{sH_AIF%-fTQ~Le9$Y|G3Iv=SAw%XkV!F|7vo@4jm@sHF_W&znraB-7-#Da@94=<rT`AMT3}YznpwMk+kD1b@yd}oS*V7nTAyR{M4$|zg(EiOs%c_AY%nI-wRSGKuv7h<&Q4S>u%%033cKazOL~O}3}|+({iSL!Th=a?@z5g_1XAwb2X|<tIyKNZY!XJbLzX!ydU)?c2wY(2hU2g;bhs;+OTjAxyRK#ZQf=q+RDHlabj#Dv?Dg6f_L{=158x^jRgV;Kz|9f9j$!&gvRrtA-e&iN>32|s#Wd*H88bJo(aZ5Cy8E4Hz*Ty{EN^KNiM}gZy#ae!R^tP2Ncqe~Kc*m;g~gO6ubY<hh_v0|F>;wtv(I%IFjJ(YH3ar_S`NyiXvWR75jYb#%4{3DP4;#M;?~m_&c5j9_z<|!|Mr-H1rdoE?3d}Wr5_;$D^cxA0^k#2vB02(-^3$s=m$+Z`#2mGS`gFzq{*7(fmN#t^;iOBEYE~T`RK6z=Z!CU)jfhoM^`_NqQ#f!i56&!kJy0pbfw};RAEUw=oe9BERbqQX7$-FTBveFT+8^#4O6IFu*N<(E2?TMm~ca=s<+ouZ_iTZ2jBEaV=~HvS@9*UEgecbGr&2q08=TwFM}0JFD0R5TY#xmufM3hDe>+ZYK!cCuQaH@(%u_aK*u;*;4FMUSKZ*H;Fm?s1I0@uX%QoCWZ1VN+Q;GmtZNE^oCR7)nFF}=F5*Po1hJ1`HaSlS=FZ4vcgCQp)KA}t+rMQ-kLrdxr+~8%Qw5-E1VvJLKRC*wX4Pw&Lb`+X>b~N?_B=Z{Cj8Vkj*A{So>9Y_13kCwD>%@$=tip6FSW7W(|S9s+s_TI`W~QhkMVt=yO!@h=Z$SmKZ{)`36v2ny5H<}ni2>QSMin`_OL}FQ#^2nb=8^QN)=f%-q8`8ydy3>T@R*E{6$}8oC0npj&Z*oXYKiPB;zgb4mH2I-g-BNw!FMyKKq*M0cODE7D#Sr%i!D|Z(B@IbFXlLlJz?RDeRDuTZu<p8WF*IHx62u?k7VtYVDI4Hw3|+?LK=s4fRd-h`qri-|k(UG_uWI(Qjhxp1BBtJ1y-m(fX~4ZA$$q@jSpDK9g?C3=zHUK6|guoG=)hZ1WRBgxdpBT<!&h)6`_N>0qyQk#d>YUbeHom6nJ=PVaW53*;d#86Ls`*S)NKxQK<B+pxsuet<ioLR?0r54f1+&s?`Oj;%8m=rR{psqWA4lrQe#f|{96?~~#1=r%Re4G2HXb0m!ZjH7N-R@kaBTGmFXc0E;dmiT?(r8aTXikLt_T>I&_+ugG*HLr%ilK~;l@EN;z!*p;QJ32p6qC4b!KjWxoqB*&<++C9%4JyL$9Cyg)BjM)7YUr#j1QNue;#)=cJ_K@>*guF*EisrtB^!G!rh~p5C*6a@ef}Ea7Q{wi6m=Q!)54uWkAdM7SqL4SmIHCKS_t}$Wm8(%LUYK!cfqLrpnUv^xSs1})(RxQJNse1YD@Y;?kU{b9Z~V^X<x0s8^^I*7kV@X4$JZNSD0FV8sS=?l#eZ|Q9kF$@evD06b}QCu%jSgvIIuQ!Pbq<V{faf?!HlW><d*Kl`HgUyx>EGUD0LgxSqIfar)C5%B!86oD>)jw@zcl-yAa(3^r(>S8TE4u4mT>+)=5|N}d78KGZiqV^f3pVYu~tmqbCqVT;h|mtNI~j0fQ0EAgwR6x=3S7>*%w>=d@BIEUFP-fQ=(j-A4W0nZs9)3gKPCP?3ng^33;uM%+r8_r3pZjmmotA++Fr_fIbdVCWLVm}?xt*Y1Ig_{%ZYKrb;1X6mUoJTj^!hhmy-oU?e*dpLjK?pyY`}$kp$eL%JE$Lb5{?5cM*O{fe*ZJ*yB3}z}`|*X-FcCMP&1Ymz7-_u@Ldhst;uT`O6?N#0-}J2EH0+2S#(b~0t}=5rF*cCu^ocR#zm#}Gh~t!~^+CX(eW&pw3^YMhV$Ag<QtxFy4O}Vn4Nr^2Pha0tUY$PO25K<9>8=Mj+sS5~dd+O$B-zU@(AaKKV4Xo3GhRG~b5)Jg-9oHy2uY75^xEn5&YbQR$JVPD1>Mdr1{@wb-_3mrDt3#0qfa*GdnDeR0zf6wep+g~?b#58cE(%8Y>KJiS6n_G^8udxxg%{rw#MB%cBcGWs&CD%gV8t-u3@ySC5?$RmDY{FHKzgmpgmYnW^b|no)S5o&5b~Dh1b=aPI?O$)12X1QJ%w%o|;#>*XsjETQ8d5Adj=&E>GoprQ(Jku;`le0KAy%zS@o;oyHbgXoOz>U$5Tvy*D;cNpI(ro4evetV4c!tfV)K>{y)O<nXX;w)f!4NpIJgzqlo<kWm;cGSU%eAL8N8M+}uf>ZQ<&6Mc>4^$IrJu!HgASv>LEkzl-4z~jvL&{>;vB9J2P_EE*%{Ibct*6BdbhMnT-+A+*t4AMnT#~#V$<Q@D*8Ne|wvmny1&E&vFDk(iTlvTgzDRC$3vzXw^5|Qy7^Xc_Tk|}-3uQa7Cs_GsvDp!n>Wm*JV^A6XiY%B!!B#IaLQ+*J%S!g}L@lb`6a4j3;O}|E&rw!V;iq_usA}s=E(CD2z+p>Py2?lJXo*rk7w~eNnj$YygASH3uslZ9%W~JG7#I>i>Nsm4vVh#Ij^zE-`&)H|4Wx~<c)#n`H{lQF%^|TI7pVGIBka}Axwm7O0BfbUe{o%C_<uT#F7=8P;FS*%@nNNRDa-z=%EtTed9n0&*X8&ps{aCt;`)<54dU*2rZ5>W$p$9)Mc(rwTVcWfV3s3;An7H!;{y5K72VOnX$9Z=NN#0Fncdn<v3AYQPzv}48UYkn9amC&~AAA$1ysokK;KxO?xcY0?l)mrju-%u)_+fNi<H;g@2glFuOPs>(=(=pRVu>>XdoH?(7b~_V%)^msC0Lj9Y;^Tg*NS=&<g7)Z<7R|_#h0PFXxoz^SKF62Q&r~~X3GKY<gaxdV!JWNW!d!18+Tgryseqq5OEVYJ>VY1Hy4*v<GmwzGjOPlmCaRWi^Z~mquDbVTyeJjFOKC;TNWDt;L3gTRA79%A36`tNw588RiBjQdc@AcN!H7JXJlE`6Hy6^=A9JJ1?LT`8z3e%B3rQPd?)*fvs)~i>B049s8<XUv)I=gaWh5W4z*o6QK}!}R*rJ1E?e!B7^cK`F(BTbXynw*n-O;&;(bcCDD(dGx1nxveXZZb+T$}3*B>pIm21#>48)DN53?UVx4+(7LmWSsSW+vnG6D&46Gr3en_=u6#HBW0bpb>x=g;Wk7f02q=bN5IZ7h!(ETHI-j<e1Wjvvv3`(ni_U4U`?sHeQI)YY~`#38F&J3Yy9bs`f+m8U^$b!pv!E3MHl#ZZ^X6f>ngHSau<Ss%!ln9FO<+hxxc=fF}8X34F7K+AZpxKdWPKs`d(8*x2;y-UQ7e9k)aL)?7Ua4jX#iv1~X{nlFBL}t$iw{r=P55B1z*q(Y%8owWE8!<cx_6N@s=Wfe2Zq4Uzed4&-DHs(mK3NIv8=4~nfg|nt^BiY4%^cDY$j|xU$@4t^hzH{8Qp~KH+3t~)L)4RF_Z9oRTsBR~w>|{Y_f%Xbogbe~3xO><;ND_>6UXV>I5x(?xVTw2U8s$xy!GI+g{v`7>@n@<1hbq^v5pvrn$F|R=2eKMG>xa?j-h}UOg%}Ied$Bt>h1Swww@$*Q%8v#9%Q%;Om~&_h=~w4fFg0r+jQo6aGd2WyoaONs82)O%)r5_8xVFHq?f`L03XVGkmNtJdKhHJX>JvOyMM7|xzmFynlOJrt8Z%`>QBWz<3~5PXGe~Dax)P)5;*gK(t)yDzycj6)<2mkegSlEoD(A}jh9@$ELGeXSh2;#c13zK@Z0PTG7k0)M%O@E4!CU>PXU)<pMFDAe$?3-s9?4jmY=N>-ocPAe+P_e27dmB;?TqlIAH3rUyE6F@||%X=?H=S!7g9(m9ORLBEH=axbZqk39J(IKbi<Ua7`$d=yDx`TFD7<KbD^5k&ywNSm0$XTpgmOnKb9=im?{1^5Rg5)HO)@6v%MjFSfqzQ42axi8D1jl{(zEQ&iNoXF4_rz|1IG^A7Z<yp!5|BJV>yyA3-ddtfRj_=c34<{Wz_rARvvi?e)2v~bUJF5Fj9=`XJt$=YkQ7=a8|Y%a6OF7Lc0&J?Rz0m$z8*cu9=-3z-lpZF%e*!Xa4`uAKz%8FHufWmgh99)wcFg7<cWjC5xT@mbfZ&TT0IL#Aod_7m(jwnRf^qdJ-d?#3ZB(~>zYTi%Km10pzU-o$lJiv6ki&U&m+#RP&_75JAE@lmhVMojox%VM^e9U7kUBEqrrZOg#{n269o3&CfQmNa#9%DSXS}2bLrx#xrnAg)+!2IP1im%f_!_I%)K;}UvmAYAAUVE0cvkIJRetsIhLL5Eijrd@_2aWABbNvQA%M@?B?mszhf_VhrG?y<UZoxd<k)A^=mRs-g+m0PW%!ZRyd^#a+0Ke;oqI*9@s_U8P>@VY@n_B-6Hy_75BfVl*@BOrI<*)mhH!-Hb?OkOv2QJ4?x7v>F(_l``>TRDakGUCflwx=LtG8{{-5ZGOzvBj$spSbG1ru#nBh#?gO!M=>Ep*$wJSBv+eqaR~5iK^5UU6-U`RIiv>_`Q7Aq;1yCg+2_$#a}ll;Q^NWWh0nUY3V)c2%5C*8W!e9vo*k37xj7`89C>EtFGHvz;E^o~siMj3vLQaN^2Xp#~jkJ_T+_?Qqkj$U>SJp;;EnS>@zc9tTapg1e_N%pj0of1)A-L+v@vJe*u<BkVo}>8Zp6>{;K$nq`{WTk*)A_74&?Oid`T5w{>N9u?a;%=tiQj9nIi_E{nK?)OUR3<SO@Q!@XHY+tgyGyt{_Q<qfSM0OOh3=aYu1T`XzWJmUAwSiSzJg2?!97`^^SHnIx{#`R!^tM6pz!Rc*b^VF*ind%&c^lG2MEq(xr(l2BWlIw?-=rj#zHAKG>x@|zBe(HbK(q)3x;z~kgtas6h+g*~6dGN4tG@v!6PmT3N!EpTlZ}*Ei19NH4h(Hfa#C4cq<A#UwjVRx%sF-Z(nsAz?wJnFbI5R|AM(qAA1$o7|0SJFx0B)7`A&)FLtFQZrd5yCw?tem6UGA*vCHZvZ4X8n9wcSSQ;afLcIO^6zyXmRB;9O^J@cXY<lch@-NU*c$6egUP@$il`EAJWfM^}h6H|viGquf{dV+wsO0;vQ&Ti(4IX4m4K~V0=;ig%)w0kB*tKq%+gPBnWA2<ZukH#EJ(_|oU|5YK0c{tvRPip9!+R9_O3(k@}AKI$mntwB2zp0^uzy`+#SIwMpuMzc3h_?HC(BPL2+U5tyk2+eV2{mig1DtsncH_oMs2QtwoD(|*{E^eh42Is{^3IdZE5&xsn|8Vzxr(0h61UnJcL<#%_BWNTNulok9(m3n{+$YJX_WFHjvswl{m_wlaPR48Wf2oKJ)e3H{CdYv^EqGV$~j_D9%1$})>{@>Z>wxx4U=z)Ys>@3PuJ3>H=b@hb7eGQ1MjIFqah`d1qUIDn{X}^18B585e3=^Tu%!totGGx^XbWcMy4b|ug*@y9Z*8oZV<=#Jmt~%%c`)oD%;2np(?IFTA{_q)THn@Bf2qpKB$`+Pur)V!i6}_d{rA67W?o!bGnjl62kkkmiYSpJOwVuc^I#MX(EF&AsVLCuga!)-|nz|<P64{t3;jLDvhION&Ie{F!G^Y21vaYruQVrJ#&hLXpmNm;$t4(cWaM)Xr7#_e~?jqa|1iC`3bns13x1z#a}1U>0!UpI9eo3=7|V_8(zq}87K96bmOPQdS32kde@WV$>*LHMn*I*kUw~XXzbYz_SjxeTUB2D**fc~S9hkLZ}fRKfelj}Z>Ld}mo3o8!M^cSJTVh}rJNiZHhwCu#Fh2V4cluL4D5yGC*WM!+Psw>;p;bq)8gT@k^)Xf&=f&noMPRWe2Obwr!NDBbB3UX{lqEveD%#Jg0?vCdv>ed$`c>wY2Qjh(M|7W{_fuU!KDk~$G1E8!%up0o{G<7)|S~g$6Pqj*D5Dem$Hj6fl&K_dL2JslU|f(zvgAUqX~{;Dp=Xr$L<G#oHjshi~3EIwe1Ht^Z2oj3y)bnr{fOcN9w0S!0seB%gVRr)4~mrpeWiBQjRq{;LK;LSjx^=g^1P!z2&qpIM2)zOWrqOW=~dFHUEB-{SeMGlN7cyR<SdnBBg!&w2vV+eF-Dt(|wgcpyx}Q4qP9c4Ntu@hf{1px*PncztEIg*x@JGeZwkz7=l8<2!r5E&!F0-K{#<YNcRMpNIVU~0sPwu`0#wdj|kcc_<Z}}X`g9ef9d=+XhmzBjLnQ>W<k&@gMK7yD}$FKsabHoQ2n5<uH}!UW<gML-e6uWxslW?;1DDaXr7zsf8;ZqE_OH2WEsRX9S-6SoO%F*K%)g%Z^Qez5r(skU9)T;u0bFkdOmwObR(HrmAUbL6aTf8`G^-dvAkUbquvjW-;bzsv4Y2{Eczoem;DTy>bQtMyr2GVIBdUiDyq273r6v>xE5v#gIHP>l^OZ^CIl~2!uY$dqB^cW?Q2;t-Sh(^>01>lMQ+Ecr^QCnx9+IjdN+@T{rC~Y&Ow|k1B3H%FJ8a%W>*;i*WX*z*#fnT(()adwG43cvcbj&1LJ$mUkJ;}ny+Zp$oysyKF?VDv5d=z<A-^dN?rW=4U$C_7LO5JH8SGeJh;5o|1z&dJ?}9A*XZeSmMlJQU9TF!w!-#RdHQN_M;t?9gv%h;bFHxs0`sPMn;(2r{a1U#h*vV>+<D<m=}r6X@y*<I6T~%pgn9Ofb7%Q4^ImZ<Ff1hlt-TroDeJq5D0S|{(BlW!fyfcZ#h)=XW}0pz-pIUpKJRIsKG)Qq1}?ZXf3;R?XZD3cW826*-K|^wN*BUOv1LLpgDW0kt%oH?5w7?pirQO(>X3X0d`~OVLfM*;bR&+_KKM%U`_rX!HAdikOph#ecj6bfkm}{%K8yZVs)do1EC03OX@%bTDQ|oPN9vxU+=B+a^?BMr;P~s_)JX3`Ed(-L*@#9gyN$ay<7l_n3dpk%y}YqI;?84z)DfY+#eo%Hvh6^++#aiLmyDoDMNev%(2uQgacmzIt&VVLlv~oCdKpTA(6T;jJf4at#QN|Jc1<|<02ewhBOlWo%2XnhFI@p+y)Ruaa}G`=z!>@XB|M2u;oFhssF@vsl<z5g??blwH10xRhX--*vm8y2oA?3NGbIxriO^>O_V^I^yw+N8e`=OyZdjr{SzPbE*Skd0kjWc+ecvn|&x3|rG#w21xUcc`e7rhd;1WyoYY05~5_W%|$U1iXc!4TB-m>p`B5~+}&PHH|2MXiSCi@c^Ai|kZBg22m*RkRSZM~lKl*swsm2N1e%03StGd)5f@<_I(95~}ut1$!yo0Y#H>2GP>*SReF6j@Tm3+&$T>~+2@B~5Guy=H$H?7pW+@u3vh4x5laHCb;+2hh}x-em0vobYgD43FKX(<8%!z!eW^wN{UQ*(u~W4QvA=R^1tn2e|yo{v<-6>QFE7R(<U8vTtl`V;gsJbFL|#o18d2_L3LXyJ=Z=(<b((>X{SAHHDsYi~1o1uIz#VcSwd*(%*5^Gh^EWE#14hTjop2*0#Xlu!ki57yrn=YqH@@P<uw2iVE$+a$ZOJ%<pNVs67p#M`0S7plwQOIz#yacl@#oW4oJ-*6B}Yj{L&$a{%q3I<YDVg`(HbCa#qKWPR)sXGTn9^-ZFU+Y@*j&q|ccZKI|8Qs?B4?orvT?pZ*JAu-}HNnC{^hQ8@TZ@nRq^Le^m57kYN`_}2w2-;ML*_RL1eST@}9I*HOeM%RK^MQEi!^sV6Zr@MgF)7m*X*-tJn#-Wi^v(~_6BEr7<4w^%IXF87Nc@%xWQ^cV*@*bZwpp^*)7Aj@!FW@8OCcb-1^XO+dQ|%qcv7$|jxgg-8fjh+1X5!B<BOVE)Anz~wSag)WaKK?{!BFhN6N!p1r~vAH=EXo=O1C&`JWui<j^|GjcM-_4+6%d=wWELC-(qX4<Yv24)jv1#uQLs)t2~ry&jnRo9IvO;AO|_kG1`|Fq*m(GX|^^fBg|2b?l)Wmqz0WaUB$Pyl-ePP@e^RfpM%t>}$Y}QN0Dkh+`M57?~O0^kKB~)Vo1j-=$>_>A}#%%a2@oJ6~69ZPQ=`wt5b8*Eid(zV8DY)M-}mknxN^k!`?85&)z$I99!wNX}#GAI^$y8E)&;zTs)&zJtN7c>Qs|ZB)5YX8l53K4lDVCfcprrIB3(?#CQE(as~wx<3`4=hbKmQIicr@1+6IY^QoPx>~5$2`dx!$Y&z!f$UIucBb6>esCjkT=Qp7J}f2_FteQYE3n2V`sOn!_UvSPObC0sLgx-g#_Xo^%8k9jvG*f3y~OWBz1j6H#<QYq_t~}kj6{oY4X^=?k`-#TKblxm*0cvm@N?);+bbq9n8=o*3stNxzU4PiXuQA)`qD7u>=4FPZ=|fBxE=Y6z6ZAxw@VYVz0uP_7>tt@+x)J*!mg`soRsZ*52p_HF|@Zp*O(J=J-6*@q!9y2pXo!~$W7vWU~On})QuzEIIIg8Y2_ZDMGyquZql{V|6i)Q@0CK!;T1}7)sE6FJwvghM?5?kYQM_zV~B6`fju#cE;sjEbkn0D!YMI}ZdA>b+xOS|#G$61inx_6X>Zkt-N%TVS>E09ws9~A#Amh}i07AWx*Ao=tC7^LyPm4YO3HrQce2B~w$N_uXwh+4VE=wUCTuKy-bLUZ`Sj#hFS@&hZzTAA2(+-jJqao)8?mV^dI}t%VD8ql+a(W-<ZglLqWCao`#{{x_A@@Tyv1E;gt!APPYh=Fqm6;(T_0-V-mMvqAmr}Ut+GS|XWX)Vz_fSjR=pE_jn3_<+5y+Wfx7;j?%kcRBespvFKdOx>S|Ac8*$~OZOyTQ18t8Y*TlgtCKCeAo^!J5<>CO^jUXBrkMc()e?GhIFDI^NsBIU!u5iBNee@RlK^$lMPwh_b!O<%-wvDaVw_a|o3_@X56S7^?u$2iW`^myS-*wVI@D8P|d)x)(&r06N#5H5}_Rd`<&fbc3zERVN7d7e1wbQq*f(ccuyAG+7iMRpI*xfJITzqX1&&d@kwY)+Lw2FIjZBl<!GB(;%I5URzk;<pQ^IN%2V+(c01~$}Kp%s-_vG%+Hrr>XZj-vqUOF5$>Zv6H`?d)gvh9j-plb5p4OJ9TOE>Nd$g-*{=ba!?3v-i`$1x{*o-E)h5<HI4;mFL!VdI(|eY2r1k+MXHzp4a5f?9xM7>@vMNq{YYSa}su$%DddP?WlKo2Hn#xCvXLB;t=XF!@(Y#=XQ6dFUFC-c?ODthA(QuZp1_S3#!K7pS;_8*nR${A59dQ=hv`pERSKo&*qLGaD~XPGC|^e<G=_uHy_KybYm}=71uxagj^7(S?MZI&7<>_$7#74&MZiOSC4L>!3kVZp1JTNK9pg$58@V>pn<dOY-8UeC+Bb7)_eP$B&y*Wz-i#Z0tVJJPd$75T@CKoVKp8tt*LVPGzb_UjW5}71c8gDoxf>`>_K_U8n7EZz@bmE>CeaFP4OW<8_n}nEo10ucJ1{x`{qw|$mk3NZvVyW*MPs3t@n9%!&y-S(lEQ~k8zso5eKS4wvn;2x5xSi;k>8?IZGZq?UU^&$|b~Js|D%PaWYo3{CW;eeyZlIdKb`0WP7%SqN6tCS}8hSb@L|~>2CDS(2AeAfEI+6zuY*Ey8JwpG%KiNC3Z~?TtGYIM(Nq{A#y^X+AT%N4LMm^zWnrc$^HNbxMJ5y+I_U^4mv|C9Fy@btDBBs1Val4F_+8GhlQW=PIh)xd6r{CBZ7cy3Gt3_P4j5|9>6$5D}cNH#6p(eYz<pzPFb(GTzW`zo^?;1oT3$tJ0D1pU0Q93o7t0D3)(7PldtRT&rA9eb&Sc5rGDtEvXYMAXxT5m{Cz>2`^G4+c3w|*w8pcRX?JD(4ICS)<-Tf}`s-Z%+c+z_P1%~CsYR@@syaK4jc!vQ*tt~n_4G|R*y={zrLt0Wi`PgC$EMecdltYNv@(vyLBEPpMy)72?_MjJ2ORXP5WXv3mMdMKz(m|cF?4mSCi}3vMu1zXhc`}%-kGYj`5gSKP;Xx<I!hq;eRJ=p=Hpd4(5Kr{sfp8%J!z!|PpWvk5HiM@*h1R{R*ekDB%bf4G~;;cF?w=RZ(F^xkG|z`*1M{G8YxvW$U)r9ahtWX9M4}}Z&q?Jux|6C;>epnQiX72vij9ROU}0Hl#=7A$0%^tda~<jT(`eCC|D@090FmFODr5}mHu_rOpA}%sW@F694y?UPJE2B$H4M>{<>OqWY`7QddHT73*~)S?SsMG{lU3XuZi$QKP^G?{@Q~ZIdwH9(~dG^jvL}Qhiw$jGm?&qV{uTSVx)WN4|NB>vEGW;V_>wD1u?k^WWlw1sUamI`G;6QonV!?R@akxvU7ZY*~tEG+^0)8*j4%#fzk~8CaQmHdQB`f4F|nSP3}J$A+$H^;#<@7Vo%jWj{{S4S{qHf@*H)~nj`&`YXlQ5P7SYDB+h<%y`Oo`wP0_Ev<G-{m7J1ni;kVXpAxB-`mRN4i+;4W5Z6$B)h4v`5qcaP)9bw?A`MS*Qs@~(HI;nR@n`ztLr<9YdMci|F;N2b+vLUcA#Q<O#f<wSruBF#2M>#kc48kk%|6#hcE>v@mVin(qMT;?6U)!Jckcs%BY~qz)JYM~Z-9gu!O9Es`dbKPQx5%lN}S$!UjSaVIhi66pht{h6<w{)*jo#_g{}{Pt;VEhXZrD=<-wYDwe%goMqg}~BI-O5NZEr^O|%QKr|*Thp4~k;l$KUpk0}^&BUY$C+n9^W*!By%tZT)KVFdDS^!8*YWaYXa?mn)1CX|D*6$Or%Icwq3+Z;H1gnA~1=GbjS>exVCDL%lv6prP69^41ci7pjWMW%IVIB`jJ-Jbja+1~jKpqChl&x?M^!PyEGHcK3a(;;}`tk8PI;iTM<F8f=ey=O>YDNg68_%l$J;~RkI8J$$KO4+FNWgMBKa9-lpznz!iL=P85s-ga3c*I?($ImztJvq+%l9H~uktR&^Fnh!mO(|~^S-s%Eh<jIGZ3Oz5K>rZ9LN%F6_CK*)vCIoBoZ-szD<`*wX57+-gJYw1Mp=e;dlN$qO~e64_EoZOkF0OttXyr(XyE7tUr=Gj!U9}r?bAm;IE3bo-j2-pkRBB$kb{GDO9`CCv3X3KyZ)j5P~Q%4{y7*}4p~&Yl&M&a8chT;m|bDb8bzAx5Ql?+^*1kg%~K>O4*nJHqglIVtE$)kIQUmT_dS1bhtA}u!~-*S2Z_(9v=SWjtFQ#F?{z#WQ@xhSLB9%NIOTE0F@D{!<fLDf{}lG@aGLErIEXDhYYV@bo$9Xt5EBPWB;>i=2$*KB|CkWivg&H6MNrgvqlUl?wQR;1o$P$~@e+=lRp9QG1+BVa%nyM%(-xyJS84lei@P!~a}v7lA+;aznklc=G0uz;x^7_di?UfGz2^d_yP9==x+++pb{#A~r(dl)2sV-Q#2d8FoCqAiAd7DlBoI*W(}OLS5k$pB`o4`#Y<N%+aoOfPnhBegv!#4G8a9#i<@d7@NN}EgJAE`)ZbMuJM;6A)Has-Wkre8eA8ya!%t{2#@ib!0#f^g5HL^MS)8qZb6Vh{E;?*x4YFh*qhMMV#iGhPVq;sz-+7Nnd_#Q+HE2a*v=(T-UXC6<10}S?vpPCD#^8Wxi^*Wa`r^iy~)TMn+?v)2vT18GRmxoBv#sYf<-A)a)ZG7XtQO!ZB!U%cFqBanua5-P&uDvYqkov=j>lm3YhgZH7C!K>+6>5Z@h(hNL%3-<IE^?iXx5aq$!Sbix4H2N2JAW#UK!+@kv|J}CV;W<KBi;blUUxlxd%Z`#aa>xd!|UK%uH4NH`=NWlPuV*5CJ%2M7mKu%3M?7aJJ087UqxE>2eP9KBtD2+S#QO({9dpWOHYCOS#%j&-CeBq4LEAQaQcn)?h7G~fHZTz$?(zWI5N7JT>Y+x?=ru&aE5g;{nXWVP)IbMiaFJ3$B^!jt!zHH{nVSsvg2#@v?K?a3i&g+t&G`u;mmbB|BYU6w@K;2y%ecp4%xe^SG1f<b!MGsx8%==BrNa<H}Df5rlpu(8|;<sT#ZYoE!^n`LQC7Z8sB?ltRCj12Bv^Bsep;y;{;Nlnwt-9=h5WE^Ug8vTihJEsG?P^&Vwzl=UE&3VO)*6<6!5k%{F6^m-Q6bgO+HQI*irV{VlvjFejeeN*z7FRN~*vUlFNZ*cD|v_PS5f^FzFJ@s@E6jdZBM-s>KSza4U@;p7!{lFkQAO6f-3801WE<uuGo$YjeyJ{wl7htLkW<=G|n&JCqY*&0Ti>|D1_?68{Z)p`z&RP>Yb`U#nnyYz{41g@l6auHc9PPH3uV$PCsTIZ#zSXLu_#|Ci+>6mo@zcdBGZK0>5a!O8$t5b3;!PP+^0dXc)!m<ouA3eC@_^gNHqs#zUp+S;51uXv6y1X#XL{r^%t*@9;cB63-L<gMw1Vn?c2=ubqft4BTr()1JiGe*C{>GtEvIbo8S;0h7p8dfdx1x^~MN8W;WxcnjUe4P^Gh1oT-8SwMwmW;d5PIwj!Lkv~@eH++H5@l;h1$)1Mu*2)Ql9wbD=Bm`<_G47v!uL~;y2stv@&&lU{7?J+y=H>D=ce&V8u$3^3_{CZgC_0!wwrs>SR$xl9J-~#2GP?)O>F$`2z%KVg^U5`cQK-=i29~_hcy@FAHsbR}pb_i>eJ|&S_*AVq?ybLgHTnS@xVeBaz?gtD96`j*jMu?(G5g-z~JH+^x+AH-RR1uM|ne5VLoN6f*j13-~&Obeth|x&N2uIqjiy#GSl&bgv+3y<^Qg(vjfm>n}6Wn1sYP<`ns;z9a_*|HxiyJ!?O>0i$t=S(+zi<Ak)jesijQdde^2(y<?xAVnYWfsCiIaA4FVyxVaZDq@#yBEZr2o5AHT+0!#HM&HdHC%)-+tO2}%GiO`Vy(&=5L@}@6_%bqFnc5n;i`b@14W4D@OmXGA^{5@sA7Zy-D*&$8z<OO6hyd-}ci(o7lyBK~Yt=SVi`R<}xUaqJBq>i>)$6VTnNAny4*SxxVYZ3Z2Dv*!tT~cg!S>0a4x2pzUz#hDQn`w&y|KsBVBm5%Ny@uxS%`XGu2p&`e;a|ExrjREUJ|2b(s)XonM#S{#;*<262t2{S&`?;Z{6NIy2~F(x*Kw2rK((1aR+w<{~8;p+gRncx)+b9suXOWZeusqlXt`(NbL~&{FUX(?<ZT5rZM04jZ8K*t2|3K^{uzOl_{JGJndnS-TTvz{UnDPaS>Zo>sUB`mVS}m{A4!8=fI(DWV!O3W3zyITTIvSLR@=tR;4JMuGx1HH=_BgvSyj{sQDNMw$O6MRR%ThF<WxfHlG4BXPoD%`|2?{edFW-F3ff6<E?)A9{uj0ndj=tYG#F7-x;9&JyQthi+z6k+!`or=^BsmVBxH6zh1A3j2OY!k9H1Kj38&8Ft&7w8c;#p$ns|86SG`aXRN1QjvrR#gIk}cg1Hvg^H|}{Y1ci;V0-#|QWC1aI)3`(BP=C<=4n=bSMQO(tvLqvLzi4-M7=5I_H#s*PapPoK0L|bx;|j!r1I2mv##V@P`xcUFpYN#K_}!|*K6s(>Tw1YEcTJj)Jr2k4T&sQ4%}6>pHF{-o;IEwIjVewE#8axuxj1NTw6W*O?grDVb!{kxtd%E?3ys?DR6)qilW`_YX@gfHyy~Vm?~EOwH_&~^bMXdamU9{Zb;1D%mh}h)>`F1aFy8djAdrRDKGDo!rVrir&J3wp8}jEsQwp5uOD@zat4D6Hj+vts4rBf)XYp^b*IkfMy0<gLj!T=kuHu8eWEC%bu$xAxk%OcX`!+&O~&%<ozAaTF=r-8G3Od#hjoXznK~;6<k|Nv${7SI$g$}-WA&U`o-;E^-HekX)xSOsR=(`a7ykGr?c_?@d5WtxgBKMEf$yuRUtInFu!ThMHmCR74uHlXJ~)Qdp9HhLG7ai$E)Vd1CNWd59?e8M5w|jlUga6Kd-|H4XFPq`m;%?=r@v}_-|?N1pDJ>V)NS-(4>W47ZERvCl5}qGNXZqau`WQ)d=2mp<49fC^iF*n2<(rEL{YV-zp2B98N96cxxCA6*Pi)aqnkm@@)(Vqt}|`ivGu((1XiS`EK(=0EM|IuCv&#+^t|1IJRf)LOj(%@oM{Y`$i!#}Y&j^s(!3ZwO5famN~B!wv$VVE;xX&m=gemYVH`6(i?UY+s2tbsqmq@DN|dEviBV?Is36&FWv^YDi3|saUe%edfYJ>cBd$aGQAk9pFPR<04OEG)Y>nrox6wNSIqijsX?R5;)<camSX9^G@&cV<*6uTOGv5V-tvOB3rdfaJ&Yr*H2isY01tS0S;yUPHm=h&^_l>}jBgd82#!eXLs7UV2JXIcr;R<R_6WLu!>}Tewx>3yvY3*@3J-CyXvS&K!cBe<Ys5KGT&;t!O*F*8wSC~Pg3iq4v-jSwkTAdL{>Gx0c`<ouq&JTed0vPx1Q&aN%#9>U2KGIrb8xIeHwbFm)Sjn_3ZR%463xF1U8Wr^F@r|Tx9$2Ev*w3if^2>&mjAdrVs2l96Ml9<6!BxDbHB8B%NzUmI0^cMLb!A?L21LvgOSSTpJyK?mMfXZxGBd9fG%#;E@{~Rk;^vbWp(1aq9U6#xJDh>Cak!o<ox!%k%atut1nhy^z;J<G6*r{##(OiY`r-0g5&f2D0PE|W7vg%xWj~BpdO}jfWxVo@L+Wi|I*4OfCpT-6K6MQ0&~szeEZl3X(ze#0de>84rky%dln<8oB$K!i>87vsZET<#I1on5n~u8cRpfPMW~{Hhr)1{zf5pY0nHbA)^rSFQ$BeNnb|6`oB`>3b2iJ|n8LtB(gCox-m*~QcbEhYgm5(3_G~;hxuJ%k$)}}W#fhGBh{M!Y*CyeXKL)7(M#=D%@*(jq9FZ0`0VeN=xxTATGMVG!`Pl%g&$oXDl73t-Jxb^#<ZTD@yp3R*}%DT$8vJ+@piEm*Ge;guaCKlGjI3MEZ$$c>+Tq>SG0~3)w9Rt5P2P{A^>$0Zfws+R=^zYO*YNnm>H1L2Px)J531moQRNVtG+VkOUyh+}i_r#?xvnkF$=*k>X<*xkAPG|{YeQat0)zYy&b9!qH`eK}9fGwN$!<&ZLFn@Cqj`LZje8O-%>+H=`=`h=awiB^zZsPZ=q8UuFG$a7VfUTb;jy%jV$C)~U)+K1gzJsK}P2xPpXU9=;;urOc|Oy`;u+rD_`Vtnh1?Fh^}Sx)@RZ<=Y2LAss0#l^y@Z~e4|_KkD5d^*;fIc%&0`<`>RiZT#7VA^Y2+@D^z>h(>D<u@Dbp*{evl&${Zz2r}057_IMN#ev!JD&gawKN1C<it2V$`aQP9)kgBWZGR<Nxm3Ny`@pl70)DQ@g=p^UDee!4JZOfGCNNa)y<z%GVOj!<Ya7)D$!H!^!4Co@{o63F|b3B@8;uj;K54^PI|XEzg{868N77v?~$^$XHmsxQn;M!&PWxPE#n-Bx;TgHCxPEzpZ$u<JCnraV=}U#7A8@0)<oP)YI9v&@G#SCZwpt_wf6_Zq&I`V@l?EjS8OSrh+vO)7FUUZ_glZsy#`@<4JS89?M8#slrbBD)#H0LrP*usMbDZ^<Knt~?L2YwU-hvWY+<WQF*V>8##D)&IEHQFWfv!un}Pa>gA=)!i%U4_W~sO<u&UO*F}L`GD@IKpuX&nC?V)WZolABXS_hkGOx~ii786^afNjt88I!lYq&biHoVgG;fWaO-XC)%h81%HTE?O?+o@<y8_BE$+ab0>UF8e&n0Y}_Pa%HO(twy<;b~uFndw82CuUv`He1s#@->Xz#UBVMH?266y%X*bspuWk<)8y9(tlNaeJ+vfN-$H-bvtl{FbH8`Q^%4*xa6UZCoD#h+O&~T-=JM;11vKKOj16H|s;t$KMt{1!OAWXNG|V8!>x$Ci8sZ2po?e}-cIWC3us;_T61b*4unM?WxRUI@b(<o@ZRGe?N(Cieou|C>)SDAM^nI8PIQpKB<aO0O7a9eg?P^{UXwrz6zO#ojXN!d1_8E_$Q^Rqg_daG`65Pb=>95_Yt4p-5N}69d9E_4c8|D>mobQ8iTYE3?=gkoN_DOLN)HZ_FuNkrD?nZ~*`}oz6A6HWR#^^?~^W5e1PRW}0IprDrEKG(`6^pCcAKb#JtCENMK7_ap_bLO&ZeC1~h4YhTocEG7=*JU*4X><R8nkGS0r8XLtBHP3vP>O6<yDXGWzpkT<@(b?-Jg6J)1%YH&hCU`W2F7>)#<7;rNs*;@80Mhc=cPaeZM{4(0<tY#DSa}fx1pyMKfAntLqD#h$FD{?tQdodooH5^~dtcOMtrH6$NSrm+M|{4AaV1%3$=vjm(AjN((6C#qDY1PGEcPVu~?$21=OjP<0<MZptl-(5-JGu;cwyeGSKN^L2g2Y1X_%#w)68cNT`Vf66HI>nBCZD`$3U)f#3ppmcinw?vK#`z_3q)`(0zCC)6&KCEnuq=<oagGZ6{$|ys2HPXv&VU6D@jI39Fk#JOrc0p<~nC(I8@^Ws8cJFESdZuy4GlO;)5lh^D?DgG%nbW$wjsDT%o~Q1(u%SibD=WwDFZ%GXC3NG1P1F_Wznb{l44UKh4RFSt*wx%)-JIX-)g7@-4~~xPRLyRASk%Z4<>F0D5yp;4dv|%TC3n<s7Mr(+Ui5)E1U9{gWyeyc*=?cP0oel6%DG+i)yVkmQa{!`{YHi&`Be!QwR>My=I@b5-PfqU;}fRDdP`ghwC35JCy!k#TM~g=olv_HrETn<+|p7toQYGYtI#@Q!HlzX*xk+==fgJYd>Q%Olb`nh>geoqtM*hSer)g+(41$zD|istwZg1b=csLuAd7=e2psyJfR<yEX}<k-G@N-myQ^8~!%idYWYsdoNonmmOU~|!Mp+vT?Ms2d`|?Kzt*{uL9TVP^PIOPlo!@106@y73LNe+4peq7f$czJf%A+bDthuF>8Q<TEHqz<j1^Z>B!SXu+=SvATZ)wtDoEY8S{O1$0ZGR`gL9hxvW671)HmebknR{j$EGx_fJU?_oxj&sgA&ISeZdv(<JyHlj`am2_)J$$kZ<jw+>)P_cJ73D1t!;6bHg-mLIIpmOIP$&od1g>|IG@2;CE9%l5#jN)ac0YWO>hA9Nn=nwcG@4nQH#g&pd9*ebgE&kVG}hsG1$}2^z#0iitt|PREt-~H}VqcvRWw}A3?JO#=+(9sa5Qkw`v(HUN@8*`Le!}n>&Mg_5M7-m9o`qE|on-+}hK`oi)=3ZBWN^nJWALTK%}s"

# Hasil model AR(2)-GARCH(1,1) pada data train (laporan ArchGarch TLKM).
MU = -0.000090
AR1 = -0.081273
AR2 = -0.078671
OMEGA = 0.000003
ALPHA = 0.039854
BETA = 0.951214
SHAPE = 5.117663

# Ramalan 10 hari bursa dari model yang diestimasi ulang pada seluruh data.
FORECAST_RETURN = np.array([
    0.0001945, -0.0013925, -0.0001908, -0.0001509, -0.0002459,
    -0.0002425, -0.0002354, -0.0002362, -0.0002367, -0.0002366
])
FORECAST_SIGMA = np.array([
    0.02265, 0.02261, 0.02258, 0.02255, 0.02252,
    0.02249, 0.02246, 0.02243, 0.02241, 0.02238
])

LM_P = [
    0.001002389, 0.0004385643, 0.0005774335, 0.0003724791,
    0.0008016306, 0.001729954, 0.002632558, 0.003825485,
    0.0001684177, 0.0003630012, 0.0003030738, 0.0003243682,
    0.001388885, 0.001380143, 0.001573441, 0.002164179,
    0.003508388, 0.00208652, 0.002172699, 0.002820041
]

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');
.stApp{background:linear-gradient(160deg,#EDE7FF 0%,#FDF0F7 45%,#E6F8FB 100%);background-attachment:fixed}
.stApp,.stApp p,.stApp h3,.stApp li{color:#1E1650;font-family:'Plus Jakarta Sans',sans-serif}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1180px;padding-top:3rem}
.hero{background:linear-gradient(120deg,#1E1650 0%,#6D3BF5 45%,#EC3E8C 78%,#FF9A3D 100%);border-radius:28px;padding:2.8rem;box-shadow:0 22px 45px rgba(109,59,245,.28)}
.hero div{font-size:2.6rem;font-weight:800;line-height:1.2;color:#fff;letter-spacing:-.03em}
.hero p{color:#fff!important;margin:.8rem 0 0;opacity:.92}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1rem;margin:1.2rem 0}
.card{border-radius:20px;padding:1.2rem 1.4rem;color:#fff;box-shadow:0 12px 26px rgba(30,22,80,.18)}
.card span{display:block;font-size:.9rem}.card b{display:block;font-size:1.9rem;font-weight:800}
.note{background:rgba(255,255,255,.82);border-radius:18px;padding:1.2rem 1.5rem;line-height:1.75;margin-bottom:1rem;border:1px solid #fff}
[data-testid="stPlotlyChart"]{background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 10px 28px rgba(30,22,80,.09)}
[role="tablist"]{gap:.6rem;border:0!important}
[role="tablist"]~div[class*="highlight"],.react-aria-SelectionIndicator{display:none!important}
[data-baseweb="tab-highlight"],[data-baseweb="tab-border"]{display:none}
[role="tab"]{background:#fff;border-radius:99px;padding:.4rem 1.3rem;height:auto}
[role="tab"][aria-selected="true"]{background:linear-gradient(90deg,#6D3BF5,#EC3E8C)}
[role="tab"][aria-selected="true"] p{color:#fff!important}
table.t{width:100%;border-collapse:collapse;background:#fff;border-radius:16px;overflow:hidden;margin-bottom:1rem;font-size:.9rem}
.t th{background:linear-gradient(90deg,#1E1650,#6D3BF5);color:#fff;padding:.6rem;text-align:left}
.t td{padding:.5rem .6rem;border-top:1px solid #EEEAFB}
</style>""", unsafe_allow_html=True)


@st.cache_data
def load():
    csv = zlib.decompress(base64.b85decode(DATA)).decode()
    df = pd.read_csv(io.StringIO(csv), parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    df["Return"] = df["Close"].pct_change()
    df = df.dropna().reset_index(drop=True)

    # Rekonstruksi volatilitas kondisional memakai parameter model hasil estimasi data train.
    r = df["Return"].to_numpy()
    e = np.zeros(len(r))
    for i in range(len(r)):
        lag1 = r[i - 1] if i >= 1 else 0.0
        lag2 = r[i - 2] if i >= 2 else 0.0
        e[i] = r[i] - (MU + AR1 * lag1 + AR2 * lag2)

    h = np.full(len(e), np.var(r[:1160]))
    for i in range(1, len(e)):
        h[i] = OMEGA + ALPHA * e[i - 1] ** 2 + BETA * h[i - 1]
    df["Vol"] = np.sqrt(np.maximum(h, 0))
    return df


def show(fig, title, height=380):
    fig.update_layout(title=dict(text=title, x=.02, font_size=16), height=height, template="plotly_white",
                      font=dict(color=INK), margin=dict(l=50, r=20, t=80, b=40),
                      paper_bgcolor="#fff", plot_bgcolor="#fff",
                      legend=dict(orientation="h", y=1.1, x=0))
    st.plotly_chart(fig, theme=None, config={"displayModeBar": False}, **FULL)


def note(html):
    st.markdown(f'<div class="note">{html}</div>', unsafe_allow_html=True)


def table(head, rows):
    cells = lambda row, tag: "".join(f"<{tag}>{v}</{tag}>" for v in row)
    body = "".join(f"<tr>{cells(r, 'td')}</tr>" for r in rows)
    st.markdown(f'<table class="t"><tr>{cells(head, "th")}</tr>{body}</table>', unsafe_allow_html=True)


df = load()
last = df.iloc[-1]
price = f"Rp{last.Close:,.0f}".replace(",", ".")
n = len(df["Return"])
n_train = int(np.floor(.8 * n))
n_test = n - n_train
half_life = np.log(.5) / np.log(ALPHA + BETA)

st.markdown(f'<div class="hero"><div>Gejolak TLKM datang bergerombol<br>dan redanya pelan</div>'
            f'<p>Analisis risiko saham Telkom Indonesia, {df.Date.iloc[0]:%d/%m/%Y} sampai {last.Date:%d/%m/%Y}</p></div>',
            unsafe_allow_html=True)

cards = [
    ("Harga penutupan terakhir", price, VIOLET, "#4B22C9"),
    ("Volatilitas ramalan H+1", "2,265%", "#D92B78", "#9D1C66"),
    ("RMSE return data test", "0,03025", "#D9570F", "#B02E3C"),
    ("Sisa efek ARCH (p-value)", "0,2745", "#0A8496", "#1F4E9E")
]
st.markdown('<div class="cards">' + "".join(
    f'<div class="card" style="background:linear-gradient(135deg,{a},{b})"><span>{name}</span><b>{value}</b></div>'
    for name, value, a, b in cards) + "</div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Pola gejolak", "Model dan risiko", "Sepuluh hari ke depan"])

with tab1:
    note("<b>Volatility clustering terindikasi.</b> Return kuadrat menunjukkan pengelompokan gejolak. "
         "Uji ARCH-LM pada residual MA(5) signifikan di seluruh lag 1–20 (seluruh p-value di bawah 0,01), "
         "sehingga pemodelan GARCH layak dilakukan.")
    fig = go.Figure(go.Bar(x=df.Date, y=df.Return * 100,
                           marker=dict(color=df.Return.abs() * 100, colorscale=SCALE, cmax=7, cmin=0, line_width=0)))
    fig.update_layout(bargap=0)
    show(fig, "Return harian (%), makin jingga makin bergejolak", 340)

    fig = go.Figure(go.Scatter(x=df.Date, y=df.Vol * 100, fill="tozeroy",
                               line=dict(color=VIOLET, width=2), fillcolor="rgba(109,59,245,.18)"))
    show(fig, "Volatilitas kondisional AR(2)-GARCH(1,1) (%)", 330)

    lags = list(range(1, 21))
    left, right = st.columns(2)
    with left:
        ac = [(df.Return ** 2).autocorr(k) for k in lags]
        show(go.Figure(go.Bar(x=lags, y=ac, marker=dict(color=lags, colorscale=SCALE))),
             "Autokorelasi return kuadrat", 300)
    with right:
        fig = go.Figure(go.Bar(x=lags, y=LM_P, marker=dict(color=lags, colorscale=SCALE)))
        fig.add_hline(y=.05, line_dash="dot", line_color=PINK)
        fig.update_yaxes(range=[0, .056])
        show(fig, "p-value ARCH-LM residual MA(5) (garis: 0,05)", 300)

with tab2:
    note("<b>Model terpilih: AR(2)-GARCH(1,1), distribusi Student-t.</b> "
         "Model GARCH(1,1) memiliki AIC dan BIC terendah dibandingkan orde GARCH yang diuji. "
         "Model mean AR(2) juga sedikit lebih baik daripada MA(5) berdasarkan AIC dan BIC.")
    table(["Model", "AIC", "BIC"], [
        ["ARCH(1)", "-5,2988", "-5,2726"],
        ["<b>AR(2)-GARCH(1,1) ✓</b>", "<b>-5,3263</b>", "<b>-5,2958</b>"],
        ["GARCH(1,2)", "-5,3254", "-5,2905"],
        ["GARCH(2,2)", "-5,3237", "-5,2844"]
    ])

    left, right = st.columns(2)
    with left:
        note("<b>Parameter model.</b><br>"
             "AR(1) = -0,081273; AR(2) = -0,078671.<br>"
             "ω = 0,000003; α = 0,039854; β = 0,951214.<br>"
             "Derajat bebas Student-t = 5,1177.<br>"
             f"<b>Persistensi:</b> α + β = {ALPHA + BETA:.4f}; waktu paruh guncangan sekitar {half_life:.0f} hari bursa.")
    with right:
        note("<b>Diagnostik dan keterbatasan.</b><br>"
             "ARCH-LM residual terstandar p = 0,2745: tidak ada sisa efek ARCH yang signifikan.<br>"
             "Ljung-Box residual kuadrat p = 0,4427: tidak ada autokorelasi kuadrat yang signifikan.<br>"
             "Ljung-Box residual p = 0,0719: tidak signifikan pada taraf 5%.<br>"
             "Namun, uji Nyblom menunjukkan parameter tidak stabil; α dan β juga tidak signifikan pada robust standard error. "
             "Negative sign bias p = 0,0356 mengindikasikan kemungkinan efek asimetris.")

    table(["Evaluasi data test (291 observasi)", "Model AR(2)-GARCH(1,1)", "Pembanding"],
          [["RMSE return", "0,03025468", "0,03045045 (rata-rata train)"],
           ["MAE return", "0,02060136", "—"],
           ["RMSE volatilitas", "0,002837256", "0,002894227 (variansi konstan)"],
           ["MAE volatilitas", "0,001042381", "—"]])
    note("<b>Pembagian data:</b> 1.160 observasi untuk train dan 291 observasi untuk test, "
         "mengikuti urutan waktu (tanpa pengacakan). Evaluasi test menggunakan peramalan rolling satu langkah ke depan "
         "dengan parameter yang tetap dari data train.")

with tab3:
    days = pd.bdate_range(last.Date + pd.offsets.BDay(), periods=10)
    note("<b>Volatilitas diperkirakan turun perlahan dari 2,265% menjadi 2,238% per hari.</b> "
         "Ramalan return rata-rata sebagian besar negatif dan kecil. Volatilitas menggambarkan besar-kecilnya gejolak, "
         "bukan kepastian arah harga saham.")
    left, right = st.columns(2)
    with left:
        fig = go.Figure(go.Bar(x=list(days.strftime("%d/%m")), y=FORECAST_SIGMA * 100,
                               text=[f"{s:.3f}%" for s in FORECAST_SIGMA * 100], textposition="outside",
                               marker=dict(color=FORECAST_SIGMA, colorscale=[[0, VIOLET], [1, PINK]])))
        fig.update_yaxes(range=[0, 2.7])
        show(fig, "Ramalan volatilitas 10 hari bursa (%)")
    with right:
        fig = go.Figure(go.Bar(x=list(days.strftime("%d/%m")), y=FORECAST_RETURN * 100,
                               text=[f"{r:+.3f}%" for r in FORECAST_RETURN * 100], textposition="outside",
                               marker=dict(color=FORECAST_RETURN, colorscale=[[0, CYAN], [1, PINK]])))
        show(fig, "Ramalan return 10 hari bursa (%)")

    table(["Tanggal", "Ramalan return", "Ramalan volatilitas"],
          [[f"{d:%d/%m/%Y}", f"{r * 100:+.4f}%", f"{s * 100:.3f}%"]
           for d, r, s in zip(days, FORECAST_RETURN, FORECAST_SIGMA)])
