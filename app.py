import base64, io, zlib

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Risiko Saham TLKM", page_icon="📡", layout="wide")
NEW = tuple(int(x) for x in st.__version__.split(".")[:2]) >= (1, 50)
FULL = {"width": "stretch"} if NEW else {"use_container_width": True}

INK, VIOLET, PINK, ORANGE, CYAN = "#1E1650", "#6D3BF5", "#EC3E8C", "#FF9A3D", "#12B5CB"
SCALE = [[0, CYAN], [.4, VIOLET], [.7, PINK], [1, ORANGE]]
DATA = "c-mc@Ne*ni35Dlb%loA=?#IbSGRQ1a2Fd=F3%L34@CX|W7dOYa>L367-@pF+{onuj@4x;gKl%NY(qGd4<kEi^_Yb#=^Y2fVys`ZCOCK)4@+W7?^M`-H<!fJo`_q2J_DStEV6``ZKYdw%>o;ELPoF<60e|)?#+yES6>|CXSLhS<2lgdLd-C-!7{AO9L$2}4u0MUjGXKj2t|#7(zwu^bjSt)Fcp=w#v>&h>e;j|~Ed%(oU)jDs@^RwlSp9)M`Ni>Syx8C3h4D&_{%C%!@99|mWB+mT$?<1D9s4WaGVo_lI&fzHm2VTcK6spba{Sqo-^H4L3GFrB0joX%R{t<w&9_v6KYI!GG`?)F@k{VW^Q{mU##=1D1>>>#dvLaR1uSPiJ68P#xSV`<Tu;6`*7?cylkv<Jukr&H=2NzK-S3?(UbL4&zUL<&v*#o1TfRY`%}?mlc-{QV9<K!a#7kzB+x&(8oX-5#$!zhx<1HSq0UYLYvH5)CQ#_vRKRNzl@w@9svH6@caN+kT9$)rv51z5T&gTq&Bym0zk1y<5d@&xI&lOnn9rkoSC)x}1tN4C$aJ78A`ConhCgA$CZ=8?S;!AAv7y4}e4&b-_c;u7*RF4<NWATE1%{O8DdiFENVZE!q-l4zc*NIp2`C5T9^R-!g?t0$L|H}5`kx%AZ^Z7b}6W5z&`E}<*^Zf$j)BFl@^$+$np2QljjPY205ogYq=J90z`ryIu+kC%h7i)gq^|#x6z57YG`2ITZr~g-gKmUGg|M~aJz~hkz``zYmLVKORw5Rd?v3-5oH~QCozmSV9|6pI^DbOc5_LneUy5*x#J|6kxe%pP%p7;zu?<L@{J`LYbI&kIsGkkp%;K}bh{QL)fwjNTRnLoqVJLtFl1Nu|Q|KaBu^p~(74&QGnuhAa~>+A6O4SV^~Z}a=$>H9|k7V4iK&k5Wf9M+TR`$-0#vAxEVa*JODF7$u$JngtWa$RqrPvcnyI6ZPbpJF^3@7jRNgZrazJo;wD8t=CCr=P{QHQ-Nw>%jHFpMRb0Kl@#PKl|f%v96aR0e}AW0sQ&bp<m-WGH`wRfBHMduld@`#Tw61fj@f#`ZYgkU-OgW)p%0B#<Nr3Wcy_C>%_u%Cd<zoALlpMU*|Ug2Ybo#v!{zSKWWeS4ccpb8|C%Ejo&j_ezpue9{ky#=x^~P&JQjRu7AGi4BS2pf4+E@bN*TUd7k(ipDDiqEMNNuoIiO7{`4o}{^1HdzV_5Vqx_3+#5vmk^7Gryf$Jl0kGx0x&HvE;%h%wKsDBAKKl1X(`=jsiPvc8@R{I`rF}|$&2XHy@lf}QwuL7%o0^DPJi{B48o$<)x-+TPB_;;{x@n!q|$UpxC<N5M4V2!U}d>Y@io;&{ZXN*ttQ(#Z?GZTOI1^#J#*ZIM4P8{#b&kp?gCqLlNzGUD|`<|acuKtaSHNK?*fA&iS{`42v)BG$6xIOaz$VZf0{NRt~XQuq~FT=jZR|@cFKOby-8|{s6!++z~u%9hHH35I)YXbbmr$E2O2kkXJ75X(kbpY3>Pvg@vu*Qe&Kl>H-G(HvnXnX?B4_5mP__JSOU-PTMf1ST<uk)AV*ZjNK_;$pF<2C*bd&a*@$-w<-Kcc=EPvhT+m+|k?DF5s?_W$(t1U#c$=P&hXd>h8A@eQ~}eL8=81OEK!9XRAqwfxEHV$GkMuf~V5epK`K=6^MR?|M+5^{PJWRrU1>_SE0IUQ}Q2DKBR~lEs&?o)}*a<I((}J<X5nUwh`8@#QFQ^uPJ~RDlQAcjL?0AB-=Tp8((eQx;!_f6e#L2HdzmHIFCs$uG)n|Aaox4~_@>r!2mVcsAcZJFxDb8F)r}wtpV~yPr=4xSaEgY`z?Dd)jyE?|wc>7u)^`x#nMxf9J1Bd5QWpzSrMw`Is;s&Bq&`?)xY7YkY-r;r`S;A7NkTpTJ(s&+hvt+fV8nzCZkch5MWF=Ta#zTwjepmqx7X4cqH_Q!dtgz3c1n^{oR-)NlJKapQh7e1D*Pay=iuenGDJ*<fGuvr}H<cr?Cc0#B~z#;37g4c{M*{`u?=#-}m9>G2cb#{Jj$H0)2`AE<vueHOn0oH^d<=M{`c<6GH3#CKXeDVJaDulaiSGvm_{>w3rbjpr%j(>PBUpDv{X&nVA4k17An4=!l$d^*ax|2m((=Og8}s$YP)o;#nu>$UUgJAa%{-}PQ`$A0E~`p#G9(|3PSzWa;gvGX9tulZUq9y{;Bo}H&VaDVW?eEP8MSEs-6Yxtjh|034)Jp&i4U&;B&IX^qUj{PUr!?gHI2ToW&lk<}waeZ)mFxPkI*LVF+&QE?AzwKW?U|rua9*uWsUmyJO_X&UXzJfULzg3@}4LI2Mdf;IDcJ32o*Qd|<ZPlkc+s|`9Vc70}(BJNVC@&Ab_fK-_)v#yxKXS3&uLYdWeU9vUHT7$JJM`&&P>}a?|0KJf-81lv{q_E0_0PtS?|n&Ld^?W@toJ1XeD8zuu6M8Vt>bz8$%}9A`?9?2-2?qK-n5slzmD6vFUyN>=Si&jME!dI1^XIr+Ozu~^p~4IdDpim+xL@yhVA}`I8mSH>$T_g?K>W?Z;t`o9^CmoJYVnlJYPHXTYS;p;s<-FJo5U;+oP|a`%}XfKLJj0JQBX2a6QPIZ~xdn#MATj`tSAb`#rth9pw4k_c?BlygzuH^Jm`m?mIr`<G%!a@9XmB<39nePy4%`=FP{6<=z+O&Bqh;S$tqm-u~mk^YELz`SuU`b$|Mu_!hr^9Khv~-}86gd|QBxZ~lPOgXQe^dGqUBfXjpLeO2Ckn^^AsPu~1E3-I9hs^4c#;7ot2-xm_svwu1sjED2>ALO>*X5hql8{gjhm*e{2_TbKZaK3%>tNQ+0fb)aP;X`@z?Zo~qj#ut^DR2JG_Bm01^ZV2R+~{xPeRV#3y93WCPs03Nd^-b|v!Ca~w*@$?$Ib8i+r@Eyd3}0f{JK6(_-E@A#$)R}`*)6~`}`p;9M9s<1GsT~UT-GW_4?X3{v7(pd|LcjfD6~h?)j8}2lu1y>o;-Ydfjb5obb=~L)e%0;9F12yWUK!`{BjI>rWL}PJJ)$dUI%B9{D}L<;9ox`6lmr^WDG3vmXxD_Z%0VM~2t$VBgLgln?HQ!_R94SfYP+UZcE3|E#`8JkEJDFTNb)dfwppExu=bUVpyrr`PW&uN;rppYQ(f_2=uK*Pk2YDRF$$&&LTkKe+IFdHtE=v-%z7Gmck+zg~Y1IGi`8$Fl>s=uga7uQ#9XrF>Q%oS|>ko6mW4)tisLU2mp*!oKt4JN{K~W_vsTX5ftZs<=J+I=<hoH?uwC>HPS9KgIdHr_GBWZ~l{a{kgGyJMW9~u0L1E?R^B|k?(uOyz9?RfaSsYyoYt%I39mL8|34>C&;`0T=T^m?~48!PqxSV*}Ut|p?y2=i}S8OQ*Q4g;GaDHX@1`LIzMi(XYpoxu5XJUclaCDgH?aN`LOs#1}@CE#g8j+!+x^(@nn0Rm)CpkvmY&f%=Te_TKqWluTTGh{d4hSVj;g;{CHygwx3hpqdmJ{pnRVGW%J#&-<QpISNpR0?ix?oe0Q+@c<_w<)4hK$oA1&d?#Ih|za87RN8X?QBl=_UD;LW>KRC{@y*&O&ecHDN&p4j^_?Hv?U+*CbaEQ0?yi_*-4Y)^~g!WdxQGV~2%B~+Lj0g3DviR)2e=ECwoS@In-x#meXJB92Bk$2a%Rl1D@h^TWz=hw>-)oN!+|K!|Y<?T?IQwB){58mJK2l!!{r!D5#}o5u@z)HTnE(EMoAzu!X8U&5yR!K0-XF^1xBI<n+3&Gy0v5I}{(e?~%X!~c_WSLUFShsmXs`20e!%0rS1kK|bppnF{<7asC-m3(bo1Tny%D$b-n8uZ)4y?X{!zd2*_;G8pZBO`znA`1V13Uzfd}<hf3FI;<^%QHd(|KCeJ@)UUzLgeUp_>fK8*2v@sgWAR{xa&ec$(%0e`-D1o;<_h*kd?pVfoq=A*x#{!w1fd)%`4E8^wvtBLizaQ(IS(=rCI`Xj)f{ZW9+AL*2<KNz3Ji|u2)tlk@OWqh5V(m(0Ur}cjNV1FNdzxR3{U4S$D8=sZCKCJiC0vz(m-$xVM`+W4r`~0%`tU#aT8{0SLpYz!}ADz$M_1fQ0C-`IY6a6Je{Zg0@&TknXdF<Q#gni3L_>)6^7{879%a>7szwg;6aC@-M4*?!e|Bz2s@0Ghh49`cj*L=M5%lK_<-}t?){)_oEe15|p%UAT5FdvNXB7d#^8~ca#!}xBLPv)cZ-TS@#J@x(G{+{~gpYz>-L;gD7{jq<r=kKWlPO-h_@68A2yD0&O_1F1rg8i7U&TkX+;eCJE@23;|*L+RTFYRgH<M=Yy=k<R2#KZaS{eI4OWw3ogK6}0QuD||%I_jUuC+E92ADr*r{lM$JL7(PlkaN9TeD_EBz<gcrsRI_Q=gxP7etGQMddv1B#z*%jwzv2aC(K{xyV3`+#`6cP>p=(B^`HQM@$L=y8&9tnYdqTo{=R2}eq9eL>}$Mh2L9|<*!$usmHK8Jzpe+3IK}bndcg5%Jn4_F2R#7~?3d1OAveANd*b;izy<rM^IMEZJf01Bay(Wq3+-*cM|)deVNc_E)@!ftN@M%)do{M#cvAml{EdG|t-zoDMqJ`}b^Yv+YyPcx)x~FJ-S5=JXLtL$>a#mv>Us~o$5$7h-S+F^v)iA#`0V~3b=7C3p}*!=X#ahW^**vLKD+a)E<U^CS66*j8vN1xVt>mo;vD_gc+o$N&w4*q7e9qP&!?;3^Xazte7gR4K2`Sb^vCn5pugr*Mt{wxGJrq(h4MQ;>#D!vdw4!I_MeQu=TpEb_P6-_fIt5V{L%SYF&@pg0{?Wr=A+N*uTp-%pZ+|6RX^Ler@iV=7i;|T1lIU<V2S!Hei^tho>qU2cszK<{_@z@_+^Yw<Cod~^Dh_R#_yj!ey6{^PZpWLllf8H{|cOFueg82A-=|MkzdAd_xe)T`((^_<Fip7=0ov(A+F3HtG{AC7@x&_D9`+>T+i#Ozhb?rzCKajIsc5$V*J(DC-k@ZGl47TyYbn*p4L@w-RpbZe3o+C-zu=2{kyJuEY=&Vw?=tC=k<E{?y=W=y&k}s{hRM^Y+uiQR~KL1=aqW+D*C5KzwKY_-yVF=8+HBOckhpN^V#dK^Vx>}a?cxe^V!PwVLfd;57hNu8RPBFrxLI{^059pf4%wI{rvO;4*Og8{OK3l{x*RV_nYqf8|9V$cRvq6zr~aKN5m4oSNHrvf5{In{QkyYksqD+DRuGJeSWVGf2|LHt((72;&S*<-M{w@xSjKV-TZY{;Bn5|b=6-(d;2{#?4|pE4|UgP?|SX^*}ES5?|%jMlurrT+wZ9<m-Bn)dVc>4efU3<x_|$hI`D|&wcn?ocuf8ty>7nx>%jSum&5<+uDAXs@V$Sio1e11@zVi(??39Uw_bnz_r96(etxf9H(wR%zrPo+yWV=^yZ9=`3%*(pUuF9i{m1=h-M{z!?f#pu5)0zJ>a!=ltN!{+!2Q7k`M2t`lpFsq!1?gydiW~FqwziCcfNY_-}&mDUtWK`^I`E-p<M8NSA90ap4|Vxsk{D~5f8gR{{hd~-hS^7{rUdiK;8A%bN*Pr|E)jZdg`Hd*JsapW7TI%zu5kd0`1fNKc>2W|9j34yFLqhR-eUq?DxMIue~3jzWaW+?)q$lef#}7^xJz3;`;P&r`}q3eYV0sx&Jp+cm4JD_j=d$&)<8V{c+W2&wjP)vv)jRe+}|U`~KeZ`sel8AQ#4O{ht=)jo)MapBC)f|1Dtr`2VQ7>#x*@|2L|OzlQ$ye?0TzeE+Yc?RxC$-*&yVQhvwV_Wx<Ed~E0cv@-BK^`LhCPYeAu-x~3K|IqgTX|3~P+x1npxBU76rw7Y<Z_{@DwZlKT@0r_qU(EI+#zP)|a<IShjX1Nt=UdLe_y4onuD|91JkNU2_WR-j{V6ft!ui~GeU|nupJ31O3HIdo;C%A8?f=WFl-KCLG=4v?$KL$N{QsSH{x6HToO)o}^;c=Y_y1Pfem|Vh-p=D_Z~HUla`uz9`RnY!?dgB-bK9<`X6VEHZ`<`$w$FDzYy1DMen-F8S5pPP`)k|(ca_+_(_jC;t013@Px1eINx=D$-}+<Q|9ADHygl;AzTKY_r?a28U9bI7p3i>VHoqNgfB9P5{C2>;ou~W7s86=_zIflCx6N;_J?FRc2i#A+rEPwDzkl`fGO?WVMO*dUD8Kc&w*T*nIL6EW@9IZ<>j7=OCl2GY`Xl^9y{2tGd&jr<EODX#&S!fAzV}OQy&sml-a6mC@m_ql1Iyt*ZM`4H_?_QQ%E#f8ZS&g-Z1*FuXZ*GRE5C(58n1xweN0=w&)xSyZS&phuk+nffbV@*+kE%#U)}H125^7y;P{>I65D+x+FQMV@^bEX+UC2oZ}+(w_}=HX_1<{%^S1eJhd*-ftJ~(gjq=Oq+j?)j?-SbQyBwe0KLO`^AKEtGz50gV9~9tn?)TfN*Cyb`@j2h6-0lwqIGy|Kw(GSO`YqnX<>^1p{Z`xcSz_Fmw_TqN_|d2N82b08{k>mn>wPiW8^1++<F^?9^!s$SFHiga;K6uKpYQEri)RLY#)JEqw)igcX|g`k7T*oyO(B1#-;bid=I1?s8Q;bHG`@@ZJpDeMc%1v|w)k$qnxE(V<$PD90?UKz)Bf{M25>+3)ot_LbADO%*(?`pKC-{&qZHs0?Q47`1GhivtmppTIGywD;=4cC*Z3yb*Z2zh%VS^jmG(7X6Xl<OKid23Px$l27ufhkI_tml-83jKitEMoYd;}xkG?OS=e*^7SI&8B)n|XOr|~}Lt5u&(lz;vv=+}G=`13c>-ef$zes<&G^)Ze|^YsUPny=@)wCb|~_t;<a_4YTui}8EC_S*OQT4-N5Uay}8x%&6n|35yRou~"

# hasil analisis R dari laporan
SIGMA = np.array([2.265, 2.261, 2.258, 2.255, 2.252, 2.249, 2.246, 2.243, 2.241, 2.238]) / 100
MEAN = np.array([.01945, -.13925, -.01908, -.01509, -.02459, -.02425, -.02354, -.02362, -.02367, -.02366]) / 100
LM_P = [.001002, .000439, .000577, .000372, .000802, .001730, .002633, .003825, .000168, .000363,
        .000303, .000324, .001389, .001380, .001573, .002164, .003508, .002087, .002173, .002820]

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
    df["Return"] = df.Close.pct_change()
    df = df.dropna().reset_index(drop=True)
    r = df.Return * 100  # estimasi GARCH data penuh (Python), satuan persen
    e = (r + .02515 + .06846 * r.shift(1).fillna(0) + .07879 * r.shift(2).fillna(0)).to_numpy()
    h = np.full(len(e), np.var(e))
    for i in range(1, len(e)):
        h[i] = .20638 + .10164 * e[i - 1] ** 2 + .85468 * h[i - 1]
    df["Vol"] = np.sqrt(h)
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

st.markdown(f'<div class="hero"><div>Gejolak TLKM datang bergerombol,<br>dan redanya pelan.</div>'
            f'<p>Analisis risiko saham Telkom Indonesia, {df.Date.iloc[0]:%d/%m/%Y} sampai {last.Date:%d/%m/%Y}</p></div>',
            unsafe_allow_html=True)

cards = [("Harga penutupan", price, VIOLET, "#4B22C9"), ("Volatilitas esok hari", "2,27%", "#D92B78", "#9D1C66"),
         ("VaR 95% satu hari", "3,52%", "#D9570F", "#B02E3C"), ("Waktu paruh guncangan", "77 hari", "#0A8496", "#1F4E9E")]
st.markdown('<div class="cards">' + "".join(
    f'<div class="card" style="background:linear-gradient(135deg,{a},{b})"><span>{n}</span><b>{v}</b></div>'
    for n, v, a, b in cards) + "</div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Pola gejolak", "Model dan risiko", "Sepuluh hari ke depan"])

with tab1:
    note("<b>Volatility clustering terjadi.</b> Gejolak besar cenderung diikuti gejolak besar, dan hari tenang diikuti "
         "hari tenang. Uji ARCH-LM signifikan di seluruh lag 1 sampai 20 (p-value di bawah 0,01).")
    fig = go.Figure(go.Bar(x=df.Date, y=df.Return * 100,
                           marker=dict(color=df.Return.abs() * 100, colorscale=SCALE, cmax=7, cmin=0, line_width=0)))
    fig.update_layout(bargap=0)
    show(fig, "Return harian (%), makin jingga makin bergejolak", 340)
    fig = go.Figure(go.Scatter(x=df.Date, y=df.Vol, fill="tozeroy", line=dict(color=VIOLET, width=2),
                               fillcolor="rgba(109,59,245,.18)"))
    show(fig, "Volatilitas GARCH (% per hari, estimasi data penuh)", 330)
    lags = list(range(1, 21))
    left, right = st.columns(2)
    with left:
        ac = [(df.Return ** 2).autocorr(k) for k in lags]
        show(go.Figure(go.Bar(x=lags, y=ac, marker=dict(color=lags, colorscale=SCALE))), "Autokorelasi return kuadrat", 300)
    with right:
        fig = go.Figure(go.Bar(x=lags, y=LM_P, marker=dict(color=lags, colorscale=SCALE)))
        fig.add_hline(y=.05, line_dash="dot", line_color=PINK)
        fig.update_yaxes(range=[0, .056])
        show(fig, "p-value ARCH-LM (garis: 0,05)", 300)

with tab2:
    note("<b>Model terbaik: AR(2)-GARCH(1,1) dengan distribusi Student-t</b>, karena AIC dan BIC-nya paling kecil. "
         "Persamaan ragam: σ²ₜ = 0,000003 + 0,0399 ε²ₜ₋₁ + 0,9512 σ²ₜ₋₁")
    table(["Model", "AIC", "BIC"], [["ARCH(1)", "-5,2988", "-5,2726"], ["<b>GARCH(1,1) ✓</b>", "<b>-5,3263</b>", "<b>-5,2958</b>"],
                                   ["GARCH(1,2)", "-5,3254", "-5,2905"], ["GARCH(2,2)", "-5,3237", "-5,2844"]])
    left, right = st.columns(2)
    with left:
        note("<b>Persisten.</b> α + β = 0,9911, efek guncangan butuh sekitar 77 hari bursa untuk tinggal separuh.<br>"
             "<b>Ekor tebal.</b> Derajat bebas t = 5,12, lonjakan ekstrem lebih sering daripada dugaan distribusi normal.<br>"
             "<b>Ragam tertangkap.</b> Tidak tersisa efek ARCH (p = 0,27).")
    with right:
        note("<b>Keterbatasan.</b> α dan β tidak signifikan dengan robust standard error. Parameter tidak stabil (uji Nyblom). "
             "Ada indikasi efek asimetris (p = 0,036). Estimasi ulang data penuh memberi α + β sekitar 0,956 "
             "(waktu paruh sekitar 15 hari).")

with tab3:
    days = pd.bdate_range(last.Date + pd.offsets.BDay(), periods=10)
    note("<b>Volatilitas diperkirakan 2,27% turun sangat pelan ke 2,24% per hari.</b> Artinya risiko belum cepat mereda. "
         "Ini perkiraan besar gejolak, bukan arah harga.")
    centre = last.Close * np.cumprod(1 + MEAN)
    spread = 1.99 * np.sqrt(np.cumsum(SIGMA ** 2))  # kuantil 97,5% t baku
    low, high = centre * (1 - spread), centre * (1 + spread)
    left, right = st.columns(2)
    with left:
        fig = go.Figure(go.Bar(x=list(days.strftime("%d/%m")), y=SIGMA * 100, text=[f"{s:.2%}" for s in SIGMA], textposition="outside",
                               marker=dict(color=SIGMA, colorscale=[[0, VIOLET], [1, PINK]])))
        fig.update_yaxes(range=[0, 2.7])
        show(fig, "Ramalan volatilitas (%)")
    with right:
        fig = go.Figure()
        fig.add_scatter(x=list(days.strftime("%d/%m")), y=high, name="Batas atas", line_color=ORANGE)
        fig.add_scatter(x=list(days.strftime("%d/%m")), y=low, name="Batas bawah", line_color=PINK, fill="tonexty", fillcolor="rgba(236,62,140,.15)")
        fig.add_scatter(x=list(days.strftime("%d/%m")), y=centre, name="Nilai tengah", line=dict(color=VIOLET, width=3))
        show(fig, "Perkiraan rentang harga 95%")
    table(["Tanggal", "Volatilitas", "Return", "Harga bawah", "Harga atas"],
          [[f"{d:%d/%m/%Y}", f"{s:.3%}", f"{m:+.3%}", f"{a:,.0f}", f"{b:,.0f}"]
           for d, s, m, a, b in zip(days, SIGMA, MEAN, low, high)])


