"""cores (escuro -> claro) e resposta a luz: (luz, pintura, brilho, aspereza, borda)"""
A_PELE=(.50,.95,.16,14,.20); A_COURO=(.46,.95,.24,18,.24); A_PELO=(.40,.95,0,1,.18); A_ACO=(.38,.95,.34,30,.30); A_PANO=(.46,.95,0,1,.14); A_LUZ=(0,1,0,1,0); A_PEDRA=(.52,.95,.06,8,.22)
B=dict(
 couro=("1a0f13 331c19 502d1f 6f4228 925c36 b97f4c dcab70",A_COURO),bota=("160e12 2c1a1a 472a20 633d2a 825436 a57549",(.44,.95,.20,16,.18)),pelo=("2e1b18 573624 86603a b48c58 d9b983 f6e3b4",(.36,.95,0,1,.16)),
 aco=("1b1c2a 34374a 565b70 7f8596 abb1ba d6dad9 fcfbf2",A_ACO),pano=("1f0b14 41141b 661f20 8a2f27 ad4631 cf6a44",A_PANO),madeira=("1f1013 41211a 693922 91552f b87a46",(.44,.95,.10,10,.14)),dente=("5a3b2c a27a4c d6b478 f3e0ac fffbe2",(.34,.80,.25,20,.1)),
 olho=("c01016 ff2a1c",A_LUZ),brilho=("ff8a50 ffd9a0",A_LUZ),ouro=("2e1a16 5e3a1e 94642a c8963c ecc764 fff2b0",A_ACO),ferrugem=("17101a 2e2022 4a3028 6a4430 8a6044 a98464 ccb498",(.50,.95,.28,18,.26)),osso=("2a1c20 54402f 86704e b69e72 dac79a f3e8c4 fffbea",(.46,.95,.10,14,.18)),
 corda=("2c1a14 56381f 87602e b48c46 dcb96c",A_PANO),escuro=("0c0810 1a1016 2c1c22",(.2,.6,0,1,.1)),branco=("9aa4b8 e4e8f0 ffffff",(.2,.4,0,1,0)),pupila=("0e0a14",A_LUZ),boca=("1c0810 4a1420 7c2a30",(.3,.8,.1,10,0)),
 terra=("3a2620 6a4a34 96704c",A_PANO))
