# -*- coding: utf-8 -*-
"""Charter — notes, KPIs and MD&A data transcribed AS REPORTED, per report (FY2025, FY2024, FY2023 here;
FY2016-FY2022 in notes_older.py). NOTES[report][topic] = dict(page=..., years=[...], rows={label: [values]}).
Units: USD millions unless the label says otherwise (customers in thousands, shares as printed). '—' -> 0.
Not disclosed -> None. Income-tax rows follow the income statement sign (benefit positive, expense negative)."""
import importlib.util as _ilu, os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
def _load(name):
    s = _ilu.spec_from_file_location(name, _os.path.join(_here, name + ".py")); m = _ilu.module_from_spec(s); s.loader.exec_module(m); return m
L = _load("labels")
from_labels = L.__dict__
globals().update({k: v for k, v in from_labels.items() if not k.startswith("_")})

NOTES = {}

def debt_rows(pairs):
    """pairs: list of (label, principal list, accreted list) -> two dicts."""
    P, A = {}, {}
    for lab, p, a in pairs:
        P[lab] = p; A[lab] = a
    return P, A

# ======================================================================================= FY2025
_P25, _A25 = debt_rows([
    ("CCO Holdings 5.500% senior notes due 2026", [750], [750]),
    ("CCO Holdings 5.125% senior notes due 2027", [3250], [3244]),
    ("CCO Holdings 5.000% senior notes due 2028", [2500], [2491]),
    ("CCO Holdings 5.375% senior notes due 2029", [1500], [1500]),
    ("CCO Holdings 6.375% senior notes due 2029", [1500], [1492]),
    ("CCO Holdings 4.750% senior notes due 2030", [3050], [3046]),
    ("CCO Holdings 4.500% senior notes due 2030", [2750], [2750]),
    ("CCO Holdings 4.250% senior notes due 2031", [3000], [3001]),
    ("CCO Holdings 7.375% senior notes due 2031", [1100], [1092]),
    ("CCO Holdings 4.750% senior notes due 2032", [1200], [1192]),
    ("CCO Holdings 4.500% senior notes due 2032", [2900], [2917]),
    ("CCO Holdings 4.500% senior notes due 2033", [1750], [1735]),
    ("CCO Holdings 4.250% senior notes due 2034", [2000], [1987]),
    ("Charter Operating 3.750% senior notes due 2028", [1000], [996]),
    ("Charter Operating 4.200% senior notes due 2028", [1250], [1247]),
    ("Charter Operating 2.250% senior notes due 2029", [1250], [1245]),
    ("Charter Operating 5.050% senior notes due 2029", [1250], [1246]),
    ("Charter Operating 6.100% senior notes due 2029", [1500], [1491]),
    ("Charter Operating 2.800% senior notes due 2031", [1600], [1591]),
    ("Charter Operating 2.300% senior notes due 2032", [1000], [995]),
    ("Charter Operating 4.400% senior notes due 2033", [1000], [992]),
    ("Charter Operating 6.650% senior notes due 2034", [900], [894]),
    ("Charter Operating 6.550% senior notes due 2034", [1500], [1487]),
    ("Charter Operating 6.384% senior notes due 2035", [2000], [1987]),
    ("Charter Operating 5.850% senior notes due 2035", [1250], [1240]),
    ("Charter Operating 5.375% senior notes due 2038", [800], [789]),
    ("Charter Operating 3.500% senior notes due 2041", [1500], [1485]),
    ("Charter Operating 3.500% senior notes due 2042", [1350], [1334]),
    ("Charter Operating 6.484% senior notes due 2045", [3500], [3471]),
    ("Charter Operating 5.375% senior notes due 2047", [2500], [2505]),
    ("Charter Operating 5.750% senior notes due 2048", [2450], [2397]),
    ("Charter Operating 5.125% senior notes due 2049", [1250], [1241]),
    ("Charter Operating 4.800% senior notes due 2050", [2800], [2798]),
    ("Charter Operating 3.700% senior notes due 2051", [2050], [2032]),
    ("Charter Operating 3.900% senior notes due 2052", [2400], [2327]),
    ("Charter Operating 5.250% senior notes due 2053", [1500], [1480]),
    ("Charter Operating 6.834% senior notes due 2055", [500], [496]),
    ("Charter Operating 6.700% senior notes due 2055", [750], [743]),
    ("Charter Operating 3.850% senior notes due 2061", [1850], [1812]),
    ("Charter Operating 4.400% senior notes due 2061", [1400], [1389]),
    ("Charter Operating 3.950% senior notes due 2062", [1400], [1380]),
    ("Charter Operating 5.500% senior notes due 2063", [1000], [986]),
    ("Charter Operating credit facilities", [11949], [11901]),
    ("Time Warner Cable 5.750% sterling senior notes due 2031", [842], [874]),
    ("Time Warner Cable 6.550% senior debentures due 2037", [1500], [1632]),
    ("Time Warner Cable 7.300% senior debentures due 2038", [1500], [1712]),
    ("Time Warner Cable 6.750% senior debentures due 2039", [1500], [1669]),
    ("Time Warner Cable 5.875% senior debentures due 2040", [1200], [1245]),
    ("Time Warner Cable 5.500% senior debentures due 2041", [1250], [1257]),
    ("Time Warner Cable 5.250% sterling senior notes due 2042", [876], [850]),
    ("Time Warner Cable 4.500% senior debentures due 2042", [1250], [1160]),
    ("TWC Enterprises 8.375% senior debentures due 2033", [1000], [1183]),
    ("Total debt", [94617], [94756]),
])

NOTES["FY2025"] = {
    T_CUST: dict(page=13, years=[2025, 2024], rows={
        C_RES_CR: [29609, 29964], C_SB_CR: [2237, 2250], C_TOT_CR: [31846, 32214],
        C_RES_ARPU: [119.05, 118.71], C_SB_ARPU: [161.50, 161.97],
        C_RES_CONN: [28563, 28763], C_SB_CONN: [2077, 2082], C_TOT_CONN: [30640, 30845],
        C_RES_INT: [27641, 28034], C_SB_INT: [2039, 2049], C_TOT_INT: [29680, 30083],
        C_RES_MOB: [11370, 9543], C_SB_MOB: [396, 315], C_TOT_MOB: [11766, 9858],
        C_RES_VID: [12072, 12327], C_SB_VID: [533, 565], C_TOT_VID: [12605, 12892],
        C_RES_VOI: [4832, 5636], C_SB_VOI: [1214, 1248], C_TOT_VOI: [6046, 6884],
        C_ENT_PSU: [357, 340],
    }),
    T_REV: dict(page="168 (note 14); 88 (MD&A)", years=[2025, 2024, 2023], rows={
        R_INT: [23765, 23360, 23032], R_MOB: [3762, 3083, 2243], R_CONN: [27527, 26443, 25275],
        R_VID: [13703, 15129, 16353], R_VOI: [1350, 1437, 1510], R_RES: [42580, 43009, 43138],
        R_SB: [4346, 4376, 4355], R_ENT: [2969, 2878, 2767], R_COM: [7315, 7254, 7122],
        R_ADV: [1468, 1780, 1551], R_OTH: [3411, 3042, 2796], R_TOT: [54774, 55085, 54607],
    }),
    T_OPEX: dict(page="172 (note 15)", years=[2025, 2024, 2023], rows={
        O_PROG: [8822, 9653, 10638], O_OCR: [6704, 6351, 5587], O_FTO25: [5165, 5183, 5236], O_CO25: [3115, 3162, 3239],
        O_MKT25: [3782, 3590, 3469], O_SBC: [673, 651, 692], O_TRANS25: [19, 0, 0], O_OTH25: [4459, 4577, 4544],
        O_TOT: [32739, 33167, 33405],
    }),
    T_AEBITDA: dict(page=94, years=[2025, 2024], rows={
        A_NI: [4987, 5083], A_NCI: [779, 770], A_INT: [5042, 5229], A_TAX: [1692, 1649], A_DA: [8711, 8673], A_SBC: [673, 651],
        A_OTH: [824, 514], A_EBITDA: [22708, 22569],
        A_OCF: [16077, 14430], A_CAPEX: [-11659, -11269], A_ACCR: [586, 1096], A_FCF: [5004, 4257], A_MGMT: [1400, 1500],
    }),
    T_CAPEX: dict(page=101, years=[2025, 2024], rows={
        X_CPE: [2260, 2172], X_SI: [1536, 1422], X_UR: [1937, 1771], X_SC: [1986, 1688], X_EXLE: [7719, 7053],
        X_RURAL: [2202, 2144], X_OTHLE: [1738, 2072], X_LE: [3940, 4216], X_TOT: [11659, 11269],
        X_COM: [1201, 1437], X_RURALI: [2208, 2152], X_MOB: [267, 245],
    }),
    T_EMPL: dict(page="Item 1 - Human Capital", years=[2025], rows={"Active full-time equivalent employees (approx.)": [91900]}),
    T_OTHOP: dict(page=174, years=[2025, 2024, 2023], rows={
        G_SPECIAL: [157, 139, 198], G_MA: [129, 0, 0], G_DISP: [130, -12, -251], G_TOT: [416, 127, -53],
    }),
    T_OTHINC: dict(page=174, years=[2025, 2024, 2023], rows={
        I_EXT: [-28, 1, -3], I_FIN: [-27, -34, 45], I_PEN: [4, -23, -216], I_EQ: [-357, -331, -343], I_TOT: [-408, -387, -517],
    }),
    T_FIN: dict(page=167, years=[2025, 2024, 2023], rows={F_CC: [96, -64, 130], F_FX: [-123, 30, -85], F_TOT: [-27, -34, 45]}),
    T_TAX: dict(page=178, years=[2025, 2024, 2023], rows={
        TX_CF: [-358, -1379, -1304], TX_CS: [-321, -357, -369], TX_C: [-679, -1736, -1673],
        TX_DF: [-943, 69, 208], TX_DS: [-70, 18, -128], TX_D: [-1013, 87, 80], TX_TOT: [-1692, -1649, -1593],
        TX_STAT: [-1566, -1575, -1439], TX_STATE: [-201, -171, -372], TX_NCI: [164, 162, 141], TX_CRED: [18, 45, 64],
        TX_ND: [-25, -29, -28], TX_UTP: [-93, -89, -41], TX_OTH: [11, 8, 82], TX_ETR: [0.227, 0.220, 0.232],
        TX_CASHF: [739, 1343, 1211], TX_CASHS: [154, 219, 213], TX_CASH: [893, 1562, 1424],
    }),
    T_DTA: dict(page=180, years=[2025, 2024], rows={
        D_CF: [397, 642], D_ACC: [902, 535], D_GROSS: [1299, 1177], D_VA: [-15, -15], D_DTA: [1284, 1162],
        D_PART: [21121, 19999], D_LACC: [4, 8], D_DTL: [21125, 20007], D_NET: [19841, 18845],
    }),
    T_DEBTSUM: dict(page="155 (note 9); 105 (Item 7A)", years=[2025, 2024], rows={
        S_UP: [27250, 27250], S_UC: [27197, 27182], S_UF: [25634, 24881], S_UR: [0.049, 0.049],
        S_SP: [55418, 56195], S_SC: [55658, 56475], S_SF: [48030, 47896], S_SR: [0.051, 0.051],
        S_CP: [11949, 10334], S_CC: [11901, 10276], S_CF: [11803, 10079], S_CR: [0.056, 0.063],
        S_TP: [94617, 93779], S_TC: [94756, 93933], S_TF: [85467, 82856], S_TR: [0.051, 0.052],
        S_AVAIL: [4400, None], S_FIXED: [0.87, 0.89], S_LEV: [4.0, None],
    }),
    T_DEBTP: dict(page="101-103 (MD&A)", years=[2025], rows=_P25),
    T_DEBTA: dict(page="101-103 (MD&A)", years=[2025], rows=_A25),
    T_MAT: dict(page=162, years=[2025], rows={
        M_P % 1: [1055], M_P % 2: [3555], M_P % 3: [5392], M_P % 4: [7279], M_P % 5: [13868], M_PT: [63468], M_PTOT: [94617],
        M_I % 1: [4817], M_I % 2: [4646], M_I % 3: [4456], M_I % 4: [4212], M_I % 5: [3659], M_IT: [36628], M_ITOT: [58418],
    }),
    T_PPE: dict(page=147, years=[2025, 2024], rows={
        P_CDS: [54559, 49211], P_CPE: [17129, 17270], P_VEH: [2408, 2251], P_BLD: [6077, 5966], P_FFE: [7785, 7624],
        P_GROSS: [87958, 82322], P_ACC: [-41514, -39409], P_NET: [46444, 42913], P_DEPR: [8.1, 7.8],
        X_GRANTS: [339, 235],
    }),
    T_INT: dict(page=150, years=[2025, 2024], rows={
        N_FR: [67471, 67462], N_GW: [29710, 29674], N_SPEC: [464, 464], N_TM: [159, 159], N_INDEF: [97804, 97759],
        N_CRG: [18315, 18294], N_CRA: [-17875, -17319], N_CRN: [440, 975], N_OG: [277, 453], N_OA: [-234, -320], N_ON: [43, 133],
        N_FG: [18592, 18747], N_FA: [-18109, -17639], N_FN: [483, 1108], N_AMORT: [0.585, 0.838],
        N_EXP % 1: [330, None], N_EXP % 2: [100, None], N_EXP % 3: [17, None], N_EXP % 4: [14, None], N_EXP % 5: [8, None], N_EXPT: [14, None], N_EXPTOT: [483, None],
    }),
    T_AP: dict(page="151-153", years=[2025, 2024], rows={
        L_AP: [1034, 880], L_DEF: [422, 456], L_PROG: [1575, 1576], L_LAB: [1365, 1365], L_CAPEX: [3296, 2906], L_INT: [1259, 1208],
        L_TAX: [521, 649], L_STB: [918, 758], L_OTH: [2166, 1889], L_TOT: [12556, 11687], L_SCF: [735, 576], L_DPP: [918, 758],
    }),
    T_LEASE: dict(page="153-155", years=[2025, 2024, 2023], rows={
        LE_EXP: [538, 516, 506], LE_CASH: [376, 378, 369], LE_ROUOBT: [344, 274, 335],
        LE_ROU: [1281, 1244, None], LE_CUR: [275, 278, None], LE_LT: [1167, 1135, None], LE_TOT: [1442, 1413, None],
        LE_TERM: [5.6, 5.6, None], LE_RATE: [0.054, 0.051, None],
        LE_M % 1: [371, None, None], LE_M % 2: [347, None, None], LE_M % 3: [297, None, None], LE_M % 4: [228, None, None], LE_M % 5: [163, None, None],
        LE_MT: [316, None, None], LE_UND: [1722, None, None], LE_DISC: [-280, None, None],
    }),
    T_SBC: dict(page="174-177", years=[2025, 2024, 2023], rows={
        K_OB: [13374, 12658, 9180], K_OG: [1499, 1381, 4278], K_OX: [-344, -373, -563], K_OCAN: [-466, -292, -237], K_OE: [14063, 13374, 12658],
        K_OWAEP: [395.99, 397.54, 398.51], K_OEX: [7495, 6766, 6051], K_OFV: [131.31, 129.30, 126.13],
        K_RB: [2951, 2371, 1266], K_RG: [1295, 1123, 1561], K_RV: [-771, -369, -358], K_RCAN: [-162, -174, -98], K_RE: [3313, 2951, 2371],
        K_RP: [349.17, 386.44, 432.11], K_UNREC: [198, None, None],
    }),
    T_BUYBACK: dict(page="164-165", years=[2025, 2024, 2023], rows={
        B_SH: [16067725, 3709465, 7879962], B_USD: [5033, 1157, 3127], B_TWSH: [291765, 157480, 220281], B_TWUSD: [99, 56, 88],
        B_EXSH: [181067, 167624, 257891], B_TOTSH: [16540557, 4034569, 8358134], B_TOTUSD: [5132, 1213, 3215],
        B_LBSH: [3757599, 980558, 950721], B_LBUSD: [1200, 335, 394], B_AUTH: [212, None, None],
        B_END: [126631549, 141946426, 145225458], B_OPT: [344375, 373278, 563297], B_RS: [11539, 13353, 10609], B_RSU: [771135, 368906, 358290], B_ESPP: [98631, 0, 0],
    }),
    T_NCI: dict(page="165-167", years=[2025, 2024, 2023], rows={
        Q_UNITS: [996296, 589319, 1079322], Q_USD: [373, 189, 427], Q_CV: [-273, -138, -240], Q_APIC: [-75, -38, -140],
        Q_CHG_NCI: [-29, 13, -104], Q_CHG_APIC: [22, -10, 78], Q_HELD: [15.5, None, None], Q_NIAN: [778, 767, 702], Q_DIST: [130, 155, 156], Q_OWN: [0.11, 0.10, 0.10],
    }),
    T_PENSION: dict(page=196, years=[2025, 2024, 2023], rows={
        PN_INT: [-95, -108, -117], PN_RET: [96, 113, 124], PN_REM: [3, -28, -223], PN_NET: [4, -23, -216],
        PN_ERR: [0.05, 0.05, 0.05], PN_DR: [0.0508, 0.0465, 0.0546],
    }),
    T_ALLOW: dict(page=172, years=[2025, 2024, 2023], rows={AL_B: [204, 268, 219], AL_C: [746, 762, 743], AL_W: [-731, -826, -694], AL_E: [219, 204, 268]}),
    T_INV: dict(page="151; 170", years=[2025, 2024, 2023], rows={
        V_EQ: [503, 376, None], V_OTH: [94, 142, None], V_TOT: [597, 518, None], V_LOSS: [357, 331, 343], V_BASIS: [145, 240, None],
        V_EIPC: [1276, 967, None], V_EIPNC: [1114, 980, None], V_CONTR: [765, 701, None], V_PREPAY: [422, 456, None],
    }),
}

# ======================================================================================= FY2024
_P24, _A24 = debt_rows([
    ("CCO Holdings 5.500% senior notes due 2026", [750], [749]),
    ("CCO Holdings 5.125% senior notes due 2027", [3250], [3240]),
    ("CCO Holdings 5.000% senior notes due 2028", [2500], [2487]),
    ("CCO Holdings 5.375% senior notes due 2029", [1500], [1500]),
    ("CCO Holdings 6.375% senior notes due 2029", [1500], [1490]),
    ("CCO Holdings 4.750% senior notes due 2030", [3050], [3045]),
    ("CCO Holdings 4.500% senior notes due 2030", [2750], [2750]),
    ("CCO Holdings 4.250% senior notes due 2031", [3000], [3001]),
    ("CCO Holdings 7.375% senior notes due 2031", [1100], [1091]),
    ("CCO Holdings 4.750% senior notes due 2032", [1200], [1191]),
    ("CCO Holdings 4.500% senior notes due 2032", [2900], [2920]),
    ("CCO Holdings 4.500% senior notes due 2033", [1750], [1733]),
    ("CCO Holdings 4.250% senior notes due 2034", [2000], [1985]),
    ("Charter Operating 4.908% senior notes due 2025", [1800], [1799]),
    ("Charter Operating 6.150% senior notes due 2026", [1100], [1094]),
    ("Charter Operating 3.750% senior notes due 2028", [1000], [995]),
    ("Charter Operating 4.200% senior notes due 2028", [1250], [1246]),
    ("Charter Operating 2.250% senior notes due 2029", [1250], [1244]),
    ("Charter Operating 5.050% senior notes due 2029", [1250], [1245]),
    ("Charter Operating 6.100% senior notes due 2029", [1500], [1489]),
    ("Charter Operating 2.800% senior notes due 2031", [1600], [1589]),
    ("Charter Operating 2.300% senior notes due 2032", [1000], [994]),
    ("Charter Operating 4.400% senior notes due 2033", [1000], [991]),
    ("Charter Operating 6.650% senior notes due 2034", [900], [893]),
    ("Charter Operating 6.550% senior notes due 2034", [1500], [1486]),
    ("Charter Operating 6.384% senior notes due 2035", [2000], [1986]),
    ("Charter Operating 5.375% senior notes due 2038", [800], [788]),
    ("Charter Operating 3.500% senior notes due 2041", [1500], [1485]),
    ("Charter Operating 3.500% senior notes due 2042", [1350], [1333]),
    ("Charter Operating 6.484% senior notes due 2045", [3500], [3470]),
    ("Charter Operating 5.375% senior notes due 2047", [2500], [2506]),
    ("Charter Operating 5.750% senior notes due 2048", [2450], [2396]),
    ("Charter Operating 5.125% senior notes due 2049", [1250], [1241]),
    ("Charter Operating 4.800% senior notes due 2050", [2800], [2797]),
    ("Charter Operating 3.700% senior notes due 2051", [2050], [2032]),
    ("Charter Operating 3.900% senior notes due 2052", [2400], [2326]),
    ("Charter Operating 5.250% senior notes due 2053", [1500], [1480]),
    ("Charter Operating 6.834% senior notes due 2055", [500], [495]),
    ("Charter Operating 3.850% senior notes due 2061", [1850], [1811]),
    ("Charter Operating 4.400% senior notes due 2061", [1400], [1389]),
    ("Charter Operating 3.950% senior notes due 2062", [1400], [1380]),
    ("Charter Operating 5.500% senior notes due 2063", [1000], [986]),
    ("Charter Operating credit facilities", [10334], [10276]),
    ("Time Warner Cable 5.750% sterling senior notes due 2031", [782], [816]),
    ("Time Warner Cable 6.550% senior debentures due 2037", [1500], [1640]),
    ("Time Warner Cable 7.300% senior debentures due 2038", [1500], [1724]),
    ("Time Warner Cable 6.750% senior debentures due 2039", [1500], [1677]),
    ("Time Warner Cable 5.875% senior debentures due 2040", [1200], [1247]),
    ("Time Warner Cable 5.500% senior debentures due 2041", [1250], [1257]),
    ("Time Warner Cable 5.250% sterling senior notes due 2042", [813], [789]),
    ("Time Warner Cable 4.500% senior debentures due 2042", [1250], [1157]),
    ("TWC Enterprises 8.375% senior debentures due 2033", [1000], [1202]),
    ("Total debt", [93779], [93933]),
])

NOTES["FY2024"] = {
    T_CUST: dict(page=13, years=[2024, 2023], rows={
        C_RES_CR: [29258, 29904], C_SB_CR: [2215, 2222], C_TOT_CR: [31473, 32126], C_MEMO_OLD: [31473, 32126],
        C_RES_ARPU: [121.04, 119.89], C_SB_ARPU: [164.08, 163.64],
        C_RES_INT: [28034, 28544], C_SB_INT: [2046, 2044], C_TOT_INT: [30080, 30588],
        C_RES_VID: [12327, 13503], C_SB_VID: [565, 619], C_TOT_VID: [12892, 14122],
        C_RES_MOB: [9568, 7519], C_SB_MOB: [315, 247], C_TOT_MOB: [9883, 7766],
        C_RES_VOI: [5636, 6712], C_SB_VOI: [1248, 1293], C_TOT_VOI: [6884, 8005],
        C_ENT_PSU: [319, 303],
    }),
    T_REV: dict(page="155 (note 13); 74 (MD&A)", years=[2024, 2023, 2022], rows={
        R_INT: [23360, 23032, 22222], R_VID: [15126, 16351, 17460], R_MOB: [3083, 2243, 1698], R_VOI: [1437, 1510, 1559],
        R_RES: [43006, 43136, 42939], R_SB: [4371, 4353, 4350], R_ENT: [2883, 2770, 2677], R_COM: [7254, 7123, 7027],
        R_ADV: [1780, 1551, 1882], R_OTH: [3045, 2797, 2174], R_TOT: [55085, 54607, 54022],
    }),
    T_OPEX: dict(page="157 (note 14)", years=[2024, 2023, 2022], rows={
        O_PROG: [9653, 10638, 11620], O_OCR: [6351, 5587, 4804], O_FTO24: [5083, 5113, 4793], O_CO24: [3221, 3302, 3294],
        O_SM: [3714, 3653, 3585], O_SBC: [651, 692, 470], O_OTH24: [4494, 4420, 4310], O_TOT: [33167, 33405, 32876],
    }),
    T_AEBITDA: dict(page=80, years=[2024, 2023], rows={
        A_NI: [5083, 4557], A_NCI: [770, 704], A_INT: [5229, 5188], A_TAX: [1649, 1593], A_DA: [8673, 8696], A_SBC: [651, 692],
        A_OTH: [514, 464], A_EBITDA: [22569, 21894], A_OCF: [14430, 14433], A_CAPEX: [-11269, -11115], A_ACCR: [1096, 172], A_FCF: [4257, 3490], A_MGMT: [1500, 1400],
    }),
    T_CAPEX: dict(page=86, years=[2024, 2023], rows={
        X_CPE: [2172, 2286], X_SI: [1422, 1368], X_UR: [1771, 1719], X_SC: [1688, 1727], X_EXLE: [7053, 7100],
        X_RURAL: [2144, 1822], X_OTHLE: [2072, 2193], X_LE: [4216, 4015], X_TOT: [11269, 11115],
        X_COM: [1437, 1560], X_RURALI: [2152, 1870], X_MOB: [245, 314],
    }),
    T_EMPL: dict(page="Item 1 - Human Capital", years=[2024], rows={"Active full-time equivalent employees (approx.)": [94500]}),
    T_DEBTP: dict(page="86-88 (MD&A)", years=[2024], rows=_P24),
    T_DEBTA: dict(page="86-88 (MD&A)", years=[2024], rows=_A24),
    T_BUYBACK: dict(page="150-151", years=[2024, 2023, 2022], rows={
        B_SH: [3709465, 7879962, 20628464], B_USD: [1157, 3127, 10095], B_TWSH: [157480, 220281, 310391], B_TWUSD: [56, 88, 182],
        B_EXSH: [167624, 257891, 301919], B_TOTSH: [4034569, 8358134, 21240774], B_TOTUSD: [1213, 3215, 10277],
        B_LBSH: [980558, 950721, 6168174], B_LBUSD: [335, 394, 3034], B_AUTH: [961, None, None],
        B_END: [141946426, 145225458, 152651396], B_OPT: [373278, 563297, 552442], B_RS: [13353, 10609, 6845], B_RSU: [368906, 358290, 591647],
    }),
    T_NCI: dict(page=151, years=[2024, 2023, 2022], rows={
        Q_UNITS: [589319, 1079322, 3171681], Q_USD: [189, 427, 1602], Q_CV: [-138, -240, -700], Q_APIC: [-38, -140, -681],
        Q_HELD: [16.5, None, None], Q_DIST: [155, 156, 110],
    }),
    T_ALLOW: dict(page=155, years=[2024, 2023, 2022], rows={AL_B: [268, 219, 157], AL_C: [762, 743, 758], AL_W: [-826, -694, -696], AL_E: [204, 268, 219]}),
    T_INV: dict(page=155, years=[2024, 2023], rows={V_EIPC: [967, 673], V_EIPNC: [980, 687], V_CONTR: [701, 616], V_PREPAY: [456, 509]}),
}

# ======================================================================================= FY2023
_P23, _A23 = debt_rows([
    ("CCO Holdings 5.500% senior notes due 2026", [750], [748]),
    ("CCO Holdings 5.125% senior notes due 2027", [3250], [3236]),
    ("CCO Holdings 5.000% senior notes due 2028", [2500], [2483]),
    ("CCO Holdings 5.375% senior notes due 2029", [1500], [1500]),
    ("CCO Holdings 6.375% senior notes due 2029", [1500], [1488]),
    ("CCO Holdings 4.750% senior notes due 2030", [3050], [3044]),
    ("CCO Holdings 4.500% senior notes due 2030", [2750], [2750]),
    ("CCO Holdings 4.250% senior notes due 2031", [3000], [3001]),
    ("CCO Holdings 7.375% senior notes due 2031", [1100], [1090]),
    ("CCO Holdings 4.750% senior notes due 2032", [1200], [1190]),
    ("CCO Holdings 4.500% senior notes due 2032", [2900], [2922]),
    ("CCO Holdings 4.500% senior notes due 2033", [1750], [1732]),
    ("CCO Holdings 4.250% senior notes due 2034", [2000], [1984]),
    ("Charter Operating senior floating rate notes due 2024", [900], [900]),
    ("Charter Operating 4.500% senior notes due 2024", [1100], [1100]),
    ("Charter Operating 4.908% senior notes due 2025", [4500], [4491]),
    ("Charter Operating 6.150% senior notes due 2026", [1100], [1091]),
    ("Charter Operating 3.750% senior notes due 2028", [1000], [993]),
    ("Charter Operating 4.200% senior notes due 2028", [1250], [1245]),
    ("Charter Operating 2.250% senior notes due 2029", [1250], [1243]),
    ("Charter Operating 5.050% senior notes due 2029", [1250], [1244]),
    ("Charter Operating 2.800% senior notes due 2031", [1600], [1588]),
    ("Charter Operating 2.300% senior notes due 2032", [1000], [993]),
    ("Charter Operating 4.400% senior notes due 2033", [1000], [991]),
    ("Charter Operating 6.650% senior notes due 2034", [900], [892]),
    ("Charter Operating 6.384% senior notes due 2035", [2000], [1985]),
    ("Charter Operating 5.375% senior notes due 2038", [800], [788]),
    ("Charter Operating 3.500% senior notes due 2041", [1500], [1484]),
    ("Charter Operating 3.500% senior notes due 2042", [1350], [1332]),
    ("Charter Operating 6.484% senior notes due 2045", [3500], [3470]),
    ("Charter Operating 5.375% senior notes due 2047", [2500], [2506]),
    ("Charter Operating 5.750% senior notes due 2048", [2450], [2394]),
    ("Charter Operating 5.125% senior notes due 2049", [1250], [1241]),
    ("Charter Operating 4.800% senior notes due 2050", [2800], [2797]),
    ("Charter Operating 3.700% senior notes due 2051", [2050], [2032]),
    ("Charter Operating 3.900% senior notes due 2052", [2400], [2324]),
    ("Charter Operating 5.250% senior notes due 2053", [1500], [1480]),
    ("Charter Operating 6.834% senior notes due 2055", [500], [495]),
    ("Charter Operating 3.850% senior notes due 2061", [1850], [1810]),
    ("Charter Operating 4.400% senior notes due 2061", [1400], [1389]),
    ("Charter Operating 3.950% senior notes due 2062", [1400], [1380]),
    ("Charter Operating 5.500% senior notes due 2063", [1000], [986]),
    ("Charter Operating credit facilities", [12413], [12359]),
    ("Time Warner Cable 5.750% sterling senior notes due 2031", [797], [836]),
    ("Time Warner Cable 6.550% senior debentures due 2037", [1500], [1648]),
    ("Time Warner Cable 7.300% senior debentures due 2038", [1500], [1735]),
    ("Time Warner Cable 6.750% senior debentures due 2039", [1500], [1685]),
    ("Time Warner Cable 5.875% senior debentures due 2040", [1200], [1249]),
    ("Time Warner Cable 5.500% senior debentures due 2041", [1250], [1257]),
    ("Time Warner Cable 5.250% sterling senior notes due 2042", [828], [803]),
    ("Time Warner Cable 4.500% senior debentures due 2042", [1250], [1153]),
    ("TWC Enterprises 8.375% senior debentures due 2033", [1000], [1220]),
    ("Total debt", [97588], [97777]),
])

NOTES["FY2023"] = {
    T_CUST: dict(page=12, years=[2023, 2022], rows={
        C_RES_CR: [29904, 29988], C_SB_CR: [2222, 2207], C_TOT_CR: [32126, 32195],
        C_RES_ARPU: [119.89, 119.38], C_SB_ARPU: [163.64, 166.36],
        C_RES_INT: [28544, 28412], C_SB_INT: [2044, 2021], C_TOT_INT: [30588, 30433],
        C_RES_VID: [13503, 14497], C_SB_VID: [619, 650], C_TOT_VID: [14122, 15147],
        C_RES_VOI: [6712, 7697], C_SB_VOI: [1293, 1286], C_TOT_VOI: [8005, 8983],
        C_RES_MOB: [7519, 5116], C_SB_MOB: [247, 176], C_TOT_MOB: [7766, 5292],
        C_ENT_PSU: [303, 284],
    }),
    T_REV: dict(page="147 (note 12)", years=[2023, 2022, 2021], rows={
        R_INT: [23032, 22222, 21094], R_VID: [16351, 17460, 17630], R_VOI: [1510, 1559, 1598], R_MOB: [2243, 1698, 1239],
        R_RES: [43136, 42939, 41561], R_SB: [4353, 4350, 4198], R_ENT: [2770, 2677, 2573], R_COM: [7123, 7027, 6771],
        R_ADV: [1551, 1882, 1594], R_OTH: [2797, 2174, 1756], R_TOT: [54607, 54022, 51682],
    }),
    T_OPEX: dict(page="150 (note 13)", years=[2023, 2022, 2021], rows={
        O_PROG: [10638, 11620, 11844], O_OCR: [5587, 4804, 4353], O_CTSC23: [8415, 8087, 7547], O_SM: [3653, 3585, 3256],
        O_OTH23: [5112, 4780, 4482], O_TOT: [33405, 32876, 31482],
    }),
    T_AEBITDA: dict(page=78, years=[2023, 2022], rows={
        A_NI: [4557, 5055], A_NCI: [704, 794], A_INT: [5188, 4556], A_TAX: [1593, 1613], A_DA: [8696, 8903], A_SBC: [692, 470],
        A_OTH: [464, 225], A_EBITDA: [21894, 21616], A_OCF: [14433, 14925], A_CAPEX: [-11115, -9376], A_ACCR: [172, 553], A_FCF: [3490, 6102], A_MGMT: [1400, 1400],
    }),
    T_CAPEX: dict(page=82, years=[2023, 2022], rows={
        X_CPE: [2286, 2207], X_SI: [1368, 1711], X_UR: [1719, 938], X_SC: [1727, 1533], X_EXLE: [7100, 6389],
        X_RURAL: [1822, 1436], X_OTHLE: [2193, 1551], X_LE: [4015, 2987], X_TOT: [11115, 9376],
        X_COM: [1560, 1511], X_RURALI: [1870, 1504], X_MOB: [314, 376],
    }),
    T_EMPL: dict(page="Item 1 - Human Capital", years=[2023], rows={"Active full-time equivalent employees (approx.)": [101100]}),
    T_OTHOP: dict(page=150, years=[2023, 2022, 2021], rows={G_SPECIAL: [198, 273, 249], G_DISP: [-251, 8, 80], G_TOT: [-53, 281, 329]}),
    T_OTHINC: dict(page=152, years=[2023, 2022, 2021], rows={
        I_EXT: [-3, -3, -144], I_FIN: [45, -95, -86], I_PEN: [-216, 254, 305], I_EQ: [-343, -100, -176], I_TOT: [-517, 56, -101],
    }),
    T_FIN: dict(page=145, years=[2023, 2022, 2021], rows={F_CC: [130, -280, -106], F_FX: [-85, 185, 20], F_TOT: [45, -95, -86]}),
    T_TAX: dict(page=156, years=[2023, 2022, 2021], rows={
        TX_CF: [-1304, -1178, -12], TX_CS: [-369, -348, -230], TX_C: [-1673, -1526, -242],
        TX_DF: [208, -55, -1049], TX_DS: [-128, -32, 223], TX_D: [80, -87, -826], TX_TOT: [-1593, -1613, -1068],
        TX_STAT: [-1439, -1567, -1341], TX_STATE: [-174, -257, -193], TX_UTP: [-158, -163, -79], TX_ND: [-34, -42, -27],
        TX_NCI: [173, 195, 163], TX_SBC: [1, 59, 163], TX_CRED: [75, 76, 46], TX_RATE: [-129, 47, 191], TX_OTH: [92, 39, 9],
    }),
    T_DTA: dict(page=157, years=[2023, 2022], rows={
        D_CF: [582, 375], D_ACC: [560, 512], D_GROSS: [1142, 887], D_VA: [-25, -40], D_DTA: [1117, 847],
        D_PART: [20061, 19899], D_LACC: [10, 6], D_DTL: [20071, 19905], D_NET: [18954, 19058],
    }),
    T_DEBTSUM: dict(page="135 (note 8); 86 (Item 7A)", years=[2023, 2022], rows={
        S_UP: [27250, 26650], S_UC: [27168, 26567], S_UF: [24750, 22426], S_UR: [0.049, 0.048],
        S_SP: [57925, 56841], S_SC: [58250, 57213], S_SF: [50742, 46905], S_SR: [0.051, 0.051],
        S_CP: [12413, 13877], S_CC: [12359, 13823], S_CF: [12237, 13467], S_CR: [0.070, 0.059],
        S_TP: [97588, 97368], S_TC: [97777, 97603], S_TF: [87729, 82798], S_TR: [0.053, 0.051],
        S_AVAIL: [5200, None],
    }),
    T_DEBTP: dict(page="83-84 (MD&A)", years=[2023], rows=_P23),
    T_DEBTA: dict(page="83-84 (MD&A)", years=[2023], rows=_A23),
    T_PPE: dict(page="127-128", years=[2023, 2022], rows={
        P_CDS: [44561, 39759], P_CPE: [17043, 17043], P_VEH: [2172, 2068], P_BLD: [5910, 5833], P_FFE: [7585, 7500],
        P_GROSS: [77271, 72203], P_ACC: [-37751, -36164], P_NET: [39520, 36039], P_DEPR: [7.6, 7.6],
    }),
    T_INT: dict(page="130-132", years=[2023, 2022], rows={
        N_FR: [67396, 67363], N_GW: [29668, 29563], N_SPEC: [464, 464], N_TM: [159, 159], N_INDEF: [97687, 97549],
        N_CRG: [18268, 18250], N_CRA: [-16523, -15478], N_CRN: [1745, 2772], N_OG: [450, 440], N_OA: [-278, -236], N_ON: [172, 204],
        N_FG: [18718, 18690], N_FA: [-16801, -15714], N_FN: [1917, 2976], N_AMORT: [1.1, 1.3],
        N_EXP % 1: [836, None], N_EXP % 2: [587, None], N_EXP % 3: [329, None], N_EXP % 4: [99, None], N_EXP % 5: [17, None], N_EXPT: [49, None], N_EXPTOT: [1917, None],
    }),
    T_AP: dict(page=134, years=[2023, 2022], rows={
        L_AP: [931, 952], L_DEF: [509, 511], L_PROG: [1736, 1914], L_LAB: [1283, 1314], L_CAPEX: [1944, 1792], L_INT: [1328, 1165],
        L_TAX: [681, 667], L_OTH: [2802, 2240], L_TOT: [11214, 10555],
    }),
    T_LEASE: dict(page="134-135", years=[2023, 2022, 2021], rows={
        LE_EXP: [506, 482, 463], LE_ROUOBT: [335, 221, 368],
        LE_ROU: [1270, 1235, None], LE_CUR: [290, 295, None], LE_LT: [1128, 1083, None], LE_TOT: [1418, 1378, None],
        LE_TERM: [5.4, 5.6, None], LE_RATE: [0.045, 0.037, None],
        LE_M % 1: [374, None, None], LE_M % 2: [341, None, None], LE_M % 3: [272, None, None], LE_M % 4: [218, None, None], LE_M % 5: [172, None, None],
        LE_MT: [274, None, None], LE_UND: [1651, None, None], LE_DISC: [-233, None, None],
    }),
    T_SBC: dict(page="152-155", years=[2023, 2022, 2021], rows={
        K_OB: [9180, 8433, 8842], K_OG: [4278, 1469, 1295], K_OX: [-563, -552, -1568], K_OCAN: [-237, -170, -136], K_OE: [12658, 9180, 8433],
        K_OWAEP: [398.51, 396.89, 362.26], K_OEX: [6051, 5320, 4102], K_OFV: [126.13, 172.24, 171.21],
        K_RB: [1266, 1294, 1651], K_RG: [1561, 638, 367], K_RV: [-358, -592, -665], K_RCAN: [-98, -74, -59], K_RE: [2371, 1266, 1294],
        K_RP: [432.11, 545.00, 449.03], K_UNREC: [390, None, None],
    }),
    T_BUYBACK: dict(page="143-144", years=[2023, 2022, 2021], rows={
        B_SH: [7879962, 20628464, 22015125], B_USD: [3127, 10095, 15038], B_TWSH: [220281, 310391, 586008], B_TWUSD: [88, 182, 393],
        B_EXSH: [257891, 301919, 626509], B_TOTSH: [8358134, 21240774, 23227642], B_TOTUSD: [3215, 10277, 15431],
        B_LBSH: [950721, 6168174, None], B_LBUSD: [394, 3034, None], B_AUTH: [170, None, None],
        B_END: [145225458, 152651396, 172741236], B_OPT: [563297, 552442, 1568488], B_RS: [10609, 6845, 4627], B_RSU: [358290, 591647, 664771],
    }),
    T_NCI: dict(page="144-145", years=[2023, 2022, 2021], rows={
        Q_UNITS: [1079322, 3171681, 3274391], Q_USD: [427, 1602, 2234], Q_CV: [-240, -700, -808], Q_APIC: [-140, -681, -1077],
        Q_CHG_NCI: [-104, -659, -2153], Q_CHG_APIC: [78, 497, 1625], Q_HELD: [17.1, None, None], Q_NIAN: [702, 792, 594], Q_DIST: [156, 110, 4],
    }),
    T_PENSION: dict(page=166, years=[2023, 2022, 2021], rows={
        PN_INT: [-117, -103, -97], PN_RET: [124, 156, 165], PN_REM: [-223, 201, 237], PN_NET: [-216, 254, 305],
        PN_PBO: [2426, 2243, None], PN_FVA: [2553, 2583, None], PN_FUND: [127, 340, None],
    }),
    T_ALLOW: dict(page=150, years=[2023, 2022, 2021], rows={AL_B: [219, 157, 217], AL_C: [743, 758, 484], AL_W: [-694, -696, -544], AL_E: [268, 219, 157]}),
    T_INV: dict(page="132; 149", years=[2023, 2022], rows={V_EQ: [684, 991], V_OTH: [149, 164], V_TOT: [833, 1155], V_EIPC: [673, 577], V_EIPNC: [687, 261], V_CONTR: [616, 505], V_PREPAY: [509, 511]}),
}

# Merge the older reports (FY2016-FY2022)
_old = _load("notes_older")
NOTES.update(_old.NOTES_OLDER)
