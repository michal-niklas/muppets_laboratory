# http://www.codewars.com/kata/help-the-general-decode-secret-enemy-messages/train/javascript

import Test as test

ENCODED = 'yFNYhdmEdViBbxc40,ROYNxwfwvjg5CHUYUhiIkp2CMIvZ.1qPz'
DECODED = 'The quick brown fox jumped over the lazy developer.'


"""
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
bdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcf
123456789012345678901234567890123456789012345678901234567890123456 78901234567890123456789012345678901234567890
abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?

bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
dhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqHabdhpF,82QsLir

ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
flxVC5WE94UA1OoD70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC

ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd
hpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqHabdhpF,82QsL


AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
1OoD70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1O

BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB
3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxV

CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC
5WE94UA1OoD70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqHa

DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD
70MkvRuPqHabdhpF,82QsLirJejtNmzZKgnB3SwTyXG ?.6YIcflxVC5WE94UA1OoD70MkvRuPqH


"     "
"?.6YI"


!@#$%^&*()_+-
!@#$%^&*()_+-

111111111111111111
OoD70MkvRuPqHabdhp


abcdefghijklmnopqrstuvwxyz
bhx,zWyLZ3pOGIhzeXTYtjAaDW


console.log ('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?'.split ('').map (function (a) {
  return device.encode (a) ;
}).join ('')) ;

	abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?
	bdfhjlnprtvxzBDFHJLNPRTVXZ13579, acegikmoqsuwyACEGIKMOQSUWY024?86.

console.log ('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?'.split ('').map (function (a) {
  return device.encode ('_'+a)[1] ;
}).join ('')) ;

	abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?
	dhlptxBFJNRVZ37,aeimquyCGKOSW048?bfjnrvzDHLPTX159 cgkoswAEIMQU.2Y6


console.log ('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?'.split ('').map (function (a) {
  return device.encode ('__'+a)[2] ;
}).join ('')) ;

	abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?
	hpxFNV3,emuCKS08bjrzHPX5 gowEMU2.dltBJRZ7aiqyGOW4?fnvDLT19cksA6QIY


"""


ENCODE_TABLE = [
'bdfhjlnprtvxzBDFHJLNPRTVXZ13579, acegikmoqsuwyACEGIKMOQSUWY024?86.',
'dhlptxBFJNRVZ37,aeimquyCGKOSW048?bfjnrvzDHLPTX159 cgkoswAEIMQU.2Y6',
'hpxFNV3,emuCKS08bjrzHPX5 gowEMU2.dltBJRZ7aiqyGOW4?fnvDLT19cksA6QIY',
 'pFV,mCS8jzP5gwM2dtJZaqGW?nDT9kAQ6hxN3euK0brHX oEU.lBR7iyO4fvL1YscI',
 'F,C8z5w2tZqWnTkQhNeKbH E.B7y4v1sYpVmSjPgMdJaG?D9A6x3u0rXoUlRiOILfc',
 ',852ZWTQNKHEByvspmjgda?9630XUROLIFCzwtqnkheb .741YVSPMJGDAxurocilf',
 '82WQKEysmga93XRLFztnhb.4YSMGAuoic,5ZTNHBvpjd?60UOICwqke 71VPJDfrxl',
 '2QEsg9XLznb4SGui,ZNBpd6UIwk 1PDrf8WKyma3RFth.YMAoc5THvj?0OCqe7lJVx',
 'Qs9Ln4GiZBdUw Pr8Km3FhYAcTv?Oq7Jl2EgXzbSu,Np6Ik1DfWyaRt.Mo5Hj0xeCV',
 'sL4iBU rK3hAT?qJ2gzS,pI1fyR.oH0exQ9nGZdwP8mFYcvO7lEXbuN6kDWatMVj5C',
 'LiUr3A?JgSp1y.HeQnZw8FcOlXu6DaMjVs4B KhTq2z,IfRo0x9GdPmYv7EbNkCtW5',
 'irAJS1.enwFOX6ajsBKT2,foxGPY7bktCLU3?gpyHQZ8cluDMV4 hqzIR09dmv5NEW',
 'rJ1ewO6jBT,oGYbtL3gyQ8lDV qI0dvN5iAS.nFXasK2fxP7kCU?pHZcuM4hzRWm9E',
 'JeOjToYt3y8D IdNiSnXs2x7C?HcMhRmWr1w6B,GbLgQlVq0v5A.FaKfPkUpZuEz49',
 'ejotyDINSX27?chmrwBGLQV05.afkpuzEJOTY38 dinsxCHMRW16,bglqvAFKP9ZU4',
 'jtDNX7cmwGQ0.fpzJT3 isCMW6blvFPZ9eoyIS2?hrBLV5akuEOY8dnxHR1,gq4KAU',
 'tN7mG0fzT sM6lFZeyS?rL5kEYdxR,qK4jDXcwQ.pJ3iCWbvP9oI2hBVauO8nHUg1A',
 'Nm0z MlZy?LkYx,KjXw.JiWv9IhVu8HgUt7GfTs6FeSr5EdRq4DcQp3CbPo2BaAnO1',
 'mzMZ?kxKX.ivIV8gtGT6erER4cpCP2anAN0 lyLY,jwJW9huHU7fsFS5dqDQ3b1BoO',
 'zZkK.vVgG6rRcC2nN yYjJ9uUfF5qQbB1mM?xXiI8tTeE4pPaA0lL,wWhH7sSdO3Do',
 'ZKvg6RCn YJuf5QBm?XIte4PAl,WHsd3Ozk.VGrc2Nyj9UFqb1Mxi8TEpa0LwhoS7D',
 'KgRnYu5B?IePlWs3z.GcNjUq1x8EaLhSoZv6C JfQmXt4A,HdOkVr2y9FbMiTpDw07',
 'gnuBIPW3.cjqxELSZ6 fmtAHOV29bipwDKRY5?elszGNU18ahovCJQX4,dkryF7TM0',
 'nBP3cqES6ftHV9iwKY?lzN1aoCQ4drFT7guIW.jxLZ mAO2bpDR5esGU8hvJX,0ykM',
 'B3qSfH9wYlNaC4rTgI.xZmObD5sUhJ,y0nPcE6tViK?z1oQdF7uWjL A2pReG8MXvk',
 '3SHwla4TIxmb5UJync6VKzod7WLApe8XMBqf9YNCrg.ZODsh,0PEti?1QFuj 2kGRv',
 'SwaTxbUycVzdWAeXBfYCgZDh0Ei1Fj2Gk3Hl4Im5Jn6Ko7Lp8Mq9Nr.Os,Pt?Qv uR',
 'wTbyVdAXfCZhE1jG3lI5nK7pM9rO,tQ vSaxUczWeBYgD0iF2kH4mJ6oL8qN.sR?Pu',
 'TydXCh1Gl5Kp9Ot SxcWBg0Fk4Jo8Ns?RwbVAfZEj3In7Mr,QvaUzeYDi2Hm6Lu.qP',
 'yXhG5pO xWgF4oN?wVfE3nM,vUeD2mL.uTdC1lK9tScB0kJ8sRbAZjI7rQazYiP6Hq',
 'XGp WFo?VEn,UDm.TCl9SBk8RAj7Qzi6Pyh5Oxg4Nwf3Mve2Lud1Ktc0JsbZIrqYaH',
 'G F?E,D.C9B8A7z6y5x4w3v2u1t0sZrYqXpWoVnUmTlSkRjQiPhOgNfMeLdKcJHIba',
 ' ?,.9876543210ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfeacdb',
 '?.86420YWUSQOMKIGECAywusqomkigeca ,97531ZXVTRPNLJHFDBzxvtrpnljbfhd',
 '.62YUQMIEAwsokgc 951XTPLHDzvrnjfb?840WSOKGCyuqmiea,73ZVRNJFBxtdlph',
 '6YQIAskc91TLDvnf?4WOGyqia7ZRJBtld.2UMEwog 5XPHzrjb80SKCume,3VNhxFp',
 'YIsc1Lvf4Oyi7RBl.UEo XHrb0Kue3Nxh6QAk9TDn?WGqaZJtd2Mwg5Pzj8SCmpV,F',
 'IcLfOiRlUoXr0u3x6A9D?GaJdMgPjSmVpYs1v4y7B.E HbKeNhQkTnWqZt2w5zFC8,',
 'cfiloruxADGJMPSVY147. behknqtwzCFILORUX0369?adgjmpsvyBEHKNQTWZ,528',
 'flrxDJPV17 ekqwCIOU06?djpvBHNTZ5,ciouAGMSY4.bhntzFLRX39agmsyEK8WQ2',
 'lxJV7eqCO0?jvHT5coAMY.htFR3amyKW8frDP1 kwIU6dpBNZ,iuGS4bnzLX9g2EsQ',
 'xVeC0jH5oM.tRayWfD1kI6pN,uSbzXgE2lJ7qO?vTcAYhF3mK8rP wUdBZiG4nQ9Ls',
 'VCj5MtaWDk6NubXEl7OvcYFm8PwdZGn9Qxe0Ho.Ryf1Ip,Szg2Jq?TAh3Kr UBs4iL',
 'C5tWkNbE7vYmPdG9x0oRfI,z2qThK B4sVjMaD6uXlOcF8wZnQeH.y1pSgJ?A3LUri',
 '5WNEvmd90RIzqh 4VMDulc8ZQHypg?3ULCtkb7YPGxof,2TKBsja6XOFwne.1SiAJr',
 'WEm9Rzh4MucZHp?UCk7Pxf2KsaXFn.SAi5Nvd0Iq VDl8Qyg3LtbYGo,TBj6Owr1eJ',
 'E9z4uZpUkPfKaF.A5v0qVlQgLbG,B6w1rWmRhMcH?C7x2sXnSiNdI D8y3tYoTJOje',
 '94ZUPKFAvqlgb,61WRMHCxsnid 83YTOJEzupkfa.50VQLGBwrmhc?72XSNIDyeotj',
 '4UKAqg,1RHxnd8YOEuka5VLBrh?2SIyoe9ZPFvlb6WMCsi 3TJzpf.0QGwmc7XjDNt',
 'UAg1Hn8OuaVBh2Io9PvbWCi3Jp.QwcXDj4Kq,RxdYEk5Lr?SyeZFl6Ms Tzf0Gt7mN',
 'A1nOaB2oPbC3pQcD4qRdE5rSeF6sTfG7tUgH8uVhI9vWiJ.wXjK,xYkL?yZlM N0zm',
 '1OBob3QDqd5SFsf7UHuh9WJwj,YLyl 0NAna2PCpc4REre6TGtg8VIvi.XKxk?mMZz',
 'Oo3DdSs7HhWw,Ll0AaPp4EeTt8IiXx?Mm1BbQq5FfUu9JjYy Nn2CcRr6GgVv.zkKZ',
 'oDS7hwL0apET8ixM1bqFU9jyN2crGV.kzO3dsHW,lAP4etIX?mBQ5fuJY nCR6ZvgK',
 'D7w0pTiMbF9y2rVkOdH,A4tXmQfJ C6vZoShLaE8x1qUjNcG.z3sWlPeI?B5uYKRng',
 '70TMFyrkd,4XQJCvoha81UNGzsle?5YRKDwpib92VOHAtmf 6ZSLExqjc.3WPIguBn',
 '0Myk,XJvh8UGse5RDpb2OAm ZLxj.WIug7TFrd4QCoa1Nzl?YKwi9VHtf6SEqcnP3B',
 'MkXv8GeRp2A LjWu7FdQo1z?KiVt6EcPn0y,JhUs5DbOmZx.IgTr4CaNlYw9HfBqS3',
 'kvGR2 juFQ1?itEP0,hsDOZ.grCNY9fqBMX8epALW7dozKV6cnyJU5bmxIT4al3HwS',
 'vR uQ?tP,sO.rN9qM8pL7oK6nJ5mI4lH3kG2jF1iE0hDZgCYfBXeAWdzVcyUbxSaTw',
 'Ru?Ps.Nq8Lo6Jm4Hk2Fi0DgYBeWzcUxaSv Qt,Or9Mp7Kn5Il3Gj1EhZCfXAdVwbyT',
 'uP.qL6mH2iDYezUavQ,rM7nI3jEZfAVbwR?sN8oJ4kF0gBWcxS tO9pK5lG1hCTdXy',
 'Pq6HiYzaQr7IjZAbRs8Jk0BcSt9Kl1CdTu.Lm2DeUv,Mn3EfVw?No4FgWx Op5yhGX',
 'qHYarIZbsJ0ctK1duL2evM3fwN4gxO5hyP6izQ7jAR8kBS9lCT.mDU,nEV?oFWXp G',
 'HaIbJcKdLeMfNgOhPiQjRkSlTmUnVoWpXqYrZs0t1u2v3w4x5y6z7A8B9C.D,EGF? ',
 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ,.?',
]


def encode_chr(ch, idx):
	ch_idx = ENCODE_TABLE[65].find(ch)
	if ch_idx < 0:
		return ch
	return ENCODE_TABLE[idx % 66][ch_idx]

def encode_str(s):
	result = []
	for i, ch in enumerate(s):
		result.append(encode_chr(ch, i))
	return ''.join(result)



def decode_chr(ch, idx):
	ch_idx = ENCODE_TABLE[idx % 66].find(ch)
	if ch_idx < 0:
		return ch
	return ENCODE_TABLE[65][ch_idx]


def decode_str(s):
	result = []
	for i, ch in enumerate(s):
		result.append(decode_chr(ch, i))
	return ''.join(result)

def decode(s):
	return decode_str(s)


def main():
	xx = encode_str(DECODED)
	test.assert_equals(xx, ENCODED)
	xx_src = decode_str(ENCODED)
	test.assert_equals(xx_src, DECODED)

	src = 'ala ma kota'
	x = src
	for i in range(70):
		x2 = encode_str(x)
		print('%d) encode(%s) = %s' % (i, x, x2))
		x = x2

main()


"""
'+*$qk5m=4VL3)9)Oy^Bg4Bql)vlMrBcB0_O)R9^=s%J+Zr4RsoCgo5/a8U#OmrwyT 99SD' should equal
'+*$qk5m=4VL3)9)Oy^Bg4Bql)vlMrBcB0_O)R9^=s%J+Zr4RsoCgo5/a8U#OmrwyT 44w7'

'42X_,Iibj3934_pL^jl/bdQ+lo4#6L0+AF(5C1Pvb6-/4R?u)EN1-MdGahhtogXAP 8ojp.eNudRzJ6cG?/dO.1C' should equal
'42X_,Iibj3934_pL^jl/bdQ+lo4#6L0+AF(5C1Pvb6-/4R?u)EN1-MdGahhtogXAP 2DtF6jmPhuZeYf ./ho6O5'

'xaeUf5yR)TUMYD)bTJ@SqD4dZr*KQvu!N)?7*3Y)%m,gl@.CVKY(Iq7x?_nQxGaC1 f$J^Ud=' should equal
'xaeUf5yR)TUMYD)bTJ@SqD4dZr*KQvu!N)?7*3Y)%m,gl@.CVKY(Iq7x?_nQxGaC1 l$e^Ah='"""
