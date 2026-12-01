# -*- coding: utf-8 -*-
"""Charter — highlights por ejercicio, extraídos de los Forms 10-K (MD&A 'Overview', 'Results of Operations',
'Liquidity and Capital Resources' y notas). Cifras en USD m salvo indicación; clientes en miles. Charter no incluye
carta del CEO ni guidance de resultados en el 10-K (sólo la previsión de capex del año siguiente desde FY2023)."""

SOURCE_NOTE = ("Fuente: Forms 10-K FY2016-FY2025 (MD&A y notas). Cifras en USD m salvo indicación, tomadas del informe más reciente que presenta "
               "cada año; KPIs de clientes en miles. Adjusted EBITDA y free cash flow son las medidas no-GAAP de la compañía. "
               "Charter no publica carta del CEO ni guidance en el 10-K; sólo anticipa el capex del ejercicio siguiente.")

HIGHLIGHTS = {
    2025: [
        "Ingresos 54.774 (−0,6%): Internet +1,7% (23.765) y servicio móvil +22% (3.762) no compensan vídeo −9,4% (13.703; menos clientes, mayor asignación a aplicaciones de streaming 'seamless entertainment' y mix de paquetes baratos) ni la caída de publicidad (−17,6%, sin ingresos políticos). Connectivity (Internet + móvil) +4,1%.",
        "Clientes (nueva definición FY2025, incluye solo-móvil): 31,8 m relaciones (−368 k); Internet 29,7 m (−403 k); vídeo 12,6 m (−287 k); líneas móviles 11,8 m (+1,9 m). Pérdidas de Internet y vídeo mejoran frente a 2024; ventas presionadas por la competencia pero compensadas por menor churn. ARPU residencial 119,05 USD/mes.",
        "Adjusted EBITDA 22.708 (+0,6%, margen 41,5%): programación −831 (8.822, 27% de los costes operativos) por mix y menos clientes de vídeo; otros costes de ingresos +353 (coste directo móvil y dispositivos); marketing +192. Income from operations 12.908 (−1,6%) por pérdida en desinversión de activos (impairment 90) y 129 de costes de la transacción Cox.",
        "Beneficio neto atribuible 4.987 (−1,9%); BPA diluido 36,21 (+3,5% por la reducción de acciones). Intereses netos 5.042 (−187, menor tipo medio y deuda); tipo efectivo 22,7%; OBBBA (jul-25) reduce el impuesto corriente (−547 m pasado a diferido) y la caja fiscal (893 vs 1.562).",
        "Caja: OCF 16.077 (+1.647, menos impuestos e intereses en efectivo); capex 11.659 (+390: soporte, evolución de red y infraestructura escalable; extensiones de línea 3.940, de ellas 2.202 rurales subvencionadas, 483 k nuevos pasos rurales); free cash flow (definición compañía) 5.004 (+747). Guidance de capex 2026: ~11,4 bn.",
        "Retornos y balance: recompras 5.132 (16,5 m acciones, incl. 1,2 bn comprados a Liberty Broadband) + 373 de unidades de Charter Holdings a A/N; acciones en circulación 126,6 m (−10,8%). Deuda principal 94.617 (tipo medio 5,1%, 87% fijo), apalancamiento CCO Holdings 4,0x; emisión de 2,0 bn en notas garantizadas 2035/2055 (sep-25) y 3,0 bn CCO Holdings 2033/2036 (ene-26). Disponibilidad en líneas 4,4 bn; caja 477.",
        "Hitos: acuerdo (16-may-25) para adquirir Cox Communications (3,5 bn + 0,5 bn en efectivo, 6,0 bn de preferentes convertibles 6,875% y ~33,6 m unidades de Charter Holdings; asume ~12,6 bn de deuda neta); A/N suspende su participación pro rata en recompras (ago-25); lanzamiento de Spectrum App Store y venta a la carta de apps de streaming; plantilla ~91.900.",
    ],
    2024: [
        "Ingresos 55.085 (+0,9%) impulsados por líneas móviles (+2,1 m; servicio móvil 3.083, +37,5%) y mayor ingreso medio por cliente; Internet 23.360 (+1,4%) pese a perder 508 k clientes por el fin del programa federal ACP, menor movilidad de hogares y competencia; vídeo 15.126 (−7,5%); publicidad +14,8% por año electoral.",
        "Clientes: 31,5 m relaciones (−653 k); Internet 30,1 m (−508 k); vídeo 12,9 m (−1,2 m); voz 6,9 m (−1,1 m); líneas móviles 9,9 m (+2,1 m). Sep-24: nueva plataforma de marca 'Life Unlimited' con precios simplificados y compromisos de servicio; acuerdos con todos los grandes programadores para incluir apps de streaming sin coste.",
        "Adjusted EBITDA 22.569 (+3,1%, margen 41,0%): programación −985 (9.653) por menos clientes de vídeo y asignación a apps; otros costes de ingresos +764 (dispositivos y coste directo móvil). Income from operations 13.118 (+4,5%).",
        "Beneficio neto atribuible 5.083 (+11,5%); BPA diluido 34,97 (+16,6%). Intereses netos 5.229 (+41, mayor tipo medio). Tipo efectivo 22,0%. Pensión: pérdida por remedición −28 (2023: −223 por valoración a base de terminación del plan).",
        "Caja: OCF 14.430 (estable); capex 11.269 (+154; extensiones de línea 4.216, de ellas 2.144 rurales; 393 k pasos rurales activados; móvil 245); free cash flow 4.257 (+767). Nueva facilidad de financiación de cuotas de equipos móviles (EIP, SPV; 1.072 dispuestos).",
        "Retornos y balance: recompras 1.213 (4,0 m acciones) + 189 a A/N; acciones en circulación 141,9 m (−2,3%). Deuda principal 93.779 (−3.809; tipo medio 5,2%, 89% fijo); disponibilidad en líneas 6,3 bn; caja 459. Plantilla ~94.500 (−6.600).",
    ],
    2023: [
        "Ingresos 54.607 (+1,1%): Internet 23.032 (+3,6%) con +155 k clientes y servicio móvil 2.243 (+32%) con +2,5 m líneas, apoyados en la oferta convergente Spectrum One y la expansión rural; vídeo 16.351 (−6,4%) y publicidad 1.551 (−17,6%, sin año electoral).",
        "Clientes: 32,1 m relaciones (−69 k); Internet 30,6 m (+155 k); vídeo 14,1 m (−1,0 m); voz 8,0 m (−978 k); líneas móviles 7,8 m (+2,5 m). Nuevo acuerdo de afiliación con Disney (sep-23) que incluye apps DTC en los paquetes; despliegue de Xumo (JV con Comcast) a nuevos clientes de vídeo desde oct-23.",
        "Adjusted EBITDA 21.894 (+1,3%, margen 40,1%): programación −982 (10.638) compensada por +783 de otros costes de ingresos (móvil) y +328 de costes de servicio (salarios). Income from operations 12.559 (+5,0%) incluye ganancia de 262 por venta de torres y 222 más de compensación en acciones (692).",
        "Beneficio neto atribuible 4.557 (−9,9%); BPA diluido 29,99 (−2,4%). Intereses netos 5.188 (+632, tipos y deuda); otros gastos −517 (pensión −216 por remedición, pérdidas en Xumo −343); tipo efectivo 23,2%.",
        "Caja: OCF 14.433 (−492; impuestos en efectivo 1.470); capex 11.115 (+1.739: extensiones de línea 4.015, de ellas 1.822 rurales con 295 k pasos activados y 1,9 bn gastados; evolución de red a multi-gigabit 1.719); free cash flow 3.490 (−2.612).",
        "Retornos y balance: recompras 3.215 (8,4 m acciones) + 427 a A/N; acciones en circulación 145,2 m (−4,9%). Deuda principal 97.588 (tipo medio 5,3%; líneas de crédito 7,0%); emisión de notas CCO Holdings 7,375% 2031 (1,1 bn); disponibilidad 5,2 bn. Plantilla ~101.100.",
    ],
    2022: [
        "Ingresos 54.022 (+4,5%): Internet 22.222 (+5,3%, +344 k clientes y precio), móvil 3.042 (+40%; +1,7 m líneas) y comercial +3,5%; vídeo 17.460 (−1,0%) y publicidad 1.882 (+18%, año electoral). Menor movilidad de hogares y menos cambios de proveedor reducen las oportunidades de venta; lanzamiento de Spectrum One (oct-22).",
        "Clientes: 32,2 m relaciones (+126 k); Internet 30,4 m (+344 k); vídeo 15,1 m (−686 k); voz 9,0 m (−920 k); líneas móviles 5,3 m (+1,7 m). Inversión en salarios y permanencia de empleados (salario mínimo 20 USD/h) y digitalización del servicio; plantilla ~101.700 (+8.000).",
        "Adjusted EBITDA 21.616 (+4,8%, margen 40,0%): programación −224 (11.620); costes de servicio +379; marketing +268; móvil +896 (3.385). Income from operations 11.962 (+13,6%) con D&A −442 (activos adquiridos totalmente depreciados).",
        "Beneficio neto atribuible 5.055 (+8,6%); BPA diluido 30,74 (+25,6%). Intereses netos 4.556 (+519); otros ingresos +56 (pensión +254, instrumentos financieros −95); tipo efectivo 21,6%; impuestos en efectivo 1.321 (+1.164, agotados los créditos fiscales).",
        "Caja: OCF 14.925 (−1.314); capex 9.376 (+1.741: extensiones de línea 2.990, de ellas 1.791 de la iniciativa rural con >200 k pasos construidos); free cash flow 6.102 (−2.582). Plan de evolución de red a multi-gigabit en tres años.",
        "Retornos y balance: recompras 10.277 (21,2 m acciones, incl. 3,0 bn a Liberty Broadband) + 1.602 a A/N; acciones en circulación 152,7 m (−11,6%). Deuda principal 97.368 (+6.170; tipo medio 5,1%); disponibilidad 4,0 bn; caja 645.",
    ],
    2021: [
        "Ingresos 51.682 (+7,5%): Internet 21.094 (+13,9%: +1,1 m clientes medios y precio/mix), móvil 2.178 (+60%), comercial +4,8%; vídeo 17.630 (+1,1%, incl. 223 de créditos COVID del año anterior); publicidad 1.594 (−6,2%, sin política).",
        "Clientes: 32,1 m relaciones (+939 k); Internet 30,1 m (+1,2 m); vídeo 15,8 m (−367 k); voz 9,9 m (−536 k); líneas móviles 3,6 m (+1,2 m). Nuevos precios multilínea de Spectrum Mobile (oct-21); menor actividad de clientes post-COVID reduce transacciones y morosidad.",
        "Adjusted EBITDA 20.630 (+11,4%, margen 39,9%): programación +443 (11.844); móvil +724; costes de servicio −79 pese al compromiso de salario mínimo de 20 USD/h. Income from operations 10.526 (+25,2%); D&A −359.",
        "Beneficio neto atribuible 4.654 (+44,4%); BPA diluido 24,47 (+58,9%). Intereses netos 4.037 (+189); pérdida por extinción de deuda −144; beneficio de pensión +305; tipo efectivo 16,7% (beneficios por compensación en acciones 163 y cambios de tipo 191); impuestos en efectivo sólo 157.",
        "Caja: OCF 16.239 (+1.677); capex 7.635 (+220); free cash flow 8.684 (+1.614), máximo histórico. Conversión de las preferentes de A/N y 2,2 bn de recompra de unidades a A/N.",
        "Retornos y balance: recompras 15.431 (23,2 m acciones, incl. 4,2 bn a Liberty Broadband) + 2.234 a A/N: 17,7 bn devueltos, 2x el FCF; acciones en circulación 172,7 m (−10,8%). Deuda principal 91.198 (+9.055); emisiones de 21,0 bn y amortizaciones de 12,1 bn. Plantilla ~93.700.",
    ],
    2020: [
        "Ingresos 48.097 (+5,1%): Internet 18.521 (+11,1%, +2,1 m clientes medios), móvil 1.364 (+88%), comercial estable; vídeo 17.432 (−1,0%, incl. −277 de créditos COVID); publicidad 1.699 (+8,4%, política). COVID-19: ofertas Remote Education (60 días gratis) y compromiso Keep Americans Connected (sin desconexiones hasta jun-20) elevan las altas netas.",
        "Clientes: 31,1 m relaciones (+1,9 m); Internet 28,9 m (+2,2 m, récord); vídeo 16,2 m (+56 k); voz 10,4 m (−148 k); líneas móviles 2,4 m (+1,3 m). Compra de licencias de espectro CBRS (464) para red 5G propia en zonas de alto tráfico.",
        "Adjusted EBITDA 18.518 (+9,9%, margen 38,5%): programación +111 (11.401, 38% de costes); costes de servicio +195 (salarios, mínimo 20 USD/h en 2 años); móvil +519 (1.765). Income from operations 8.405 (+29,1%); D&A −222.",
        "Beneficio neto atribuible 3.222 (+93%); BPA diluido 15,40 (+107%). Intereses netos 3.848 (+51); pérdida por extinción de deuda −143; tipo efectivo 14,6% (compensación en acciones 290); impuestos en efectivo 123.",
        "Caja: OCF 14.562 (+2.814, mejor capital circulante por COVID); capex 7.415 (+220; móvil 508); free cash flow 7.070 (+2.462). Recompras 11.217 (20,2 m acciones) + 1.462 a A/N; acciones en circulación 193,7 m (−7,7%).",
        "Balance: deuda principal 82.143 (+3.727); emisiones 15,8 bn / amortizaciones 12,1 bn; caja 1.001 (3,5 bn a cierre de 2019 usados en recompras); plantilla ~96.100 (+1.000).",
    ],
    2019: [
        "Ingresos 45.764 (+4,9%): Internet 16.667 (+9,8%: +790 clientes medios, +696 precio), móvil 726 (lanzado en 2S18), comercial +3,7%; vídeo 17.607 (+1,5%: precio +758 compensa −412 de clientes); publicidad −12,1% (sin política). Integración de TWC/Bright House prácticamente concluida; ~85% de la base residencial en paquetes Spectrum (SPP).",
        "Clientes: 29,2 m relaciones (+1,1 m); Internet 26,7 m (+1,4 m); vídeo 16,1 m (−462 k); voz 10,6 m (−599 k); líneas móviles 1,1 m (+948 k). Programa BYOD de Spectrum Mobile extendido a todos los canales (2T19).",
        "Adjusted EBITDA 16.855 (+5,0%, margen 36,8%): programación +166 (11.290, 39% de costes); móvil +900 (1.246, pérdidas de lanzamiento); costes de servicio −50 (menos llamadas y visitas). Income from operations 6.511 (+24,7%); D&A −392; costes de fusión y reestructuración −87 (10).",
        "Beneficio neto atribuible 1.668 (+35,6%); BPA diluido 7,45 (+42,7%). Intereses netos 3.797 (+257); pensión −69; tipo efectivo 18,1%; impuestos en efectivo 71.",
        "Caja: OCF 11.748 (estable); capex 7.195 (−1.930 tras completar la conversión all-digital y el despliegue DOCSIS 3.1; intensidad de capex 15,7% de ingresos vs 20,9%); free cash flow 4.608 (+2.436). Adopción de ASC 842: ROU 1.092.",
        "Retornos y balance: recompras 6.873 (17,4 m acciones) + 885 a A/N; acciones en circulación 210,0 m (−6,8%). Deuda principal 78.416 (+6.455); emisiones 19,7 bn / amortizaciones 13,3 bn; caja 3.483 (pre-financiación). Plantilla ~95.100 (−2.900).",
    ],
    2018: [
        "Ingresos 43.634 (+4,9%): Internet 15.181 (+7,7%), comercial 6.193 (+4,6%), publicidad 1.785 (+18,2%, política); vídeo 17.348 (+4,4% por precio); voz −16,8%. Primer año con ingresos móviles (106) tras lanzar Spectrum Mobile (MVNO con Verizon) a mitad de año: impacto estimado −240 en Adjusted EBITDA y −594 en FCF.",
        "Clientes: 28,1 m relaciones (+942 k); Internet 25,3 m (+1,3 m); vídeo 16,6 m (−344 k); voz 11,2 m (−168 k); 134 k líneas móviles. Conversión all-digital de las áreas legadas de TWC/Bright House completada; velocidad mínima duplicada a 200 Mbps y Gig casi en toda la huella (DOCSIS 3.1).",
        "Adjusted EBITDA 16.059 (+5,0%, margen 36,8%): programación +528 (11.124, 40% de costes); móvil 346; costes de servicio +92; marketing estable. Income from operations 5.221 (+27,2%); D&A −270; costes de fusión y reestructuración 97 (−254).",
        "Beneficio neto atribuible 1.230 (2017: 9.895 por el beneficio fiscal de la reforma); BPA diluido 5,22. Intereses netos 3.540 (+450); beneficio de pensión +192 (remedición); pérdida en instrumentos financieros −110 (cross-currency sobre notas en libras); tipo efectivo 10,7%.",
        "Caja: OCF 11.767 (−187); capex 9.125 (+444; all-digital 344, móvil 242, extensiones de línea 1.373 por condiciones regulatorias de la fusión); free cash flow 2.172 (−1.921). La compañía anticipa una reducción significativa del capex en 2019.",
        "Retornos y balance: recompras 4.399 (14,4 m acciones) + 656 a A/N; acciones en circulación 225,4 m (−5,5%). Deuda principal 71.961 (+2.958); caja 551 + 214 restringida. Plantilla ~98.000 (+3.200). Adopción de ASC 606 (efecto acumulado +69 en patrimonio).",
    ],
    2017: [
        "Primer año completo tras las adquisiciones de TWC y Bright House (18-may-16): ingresos 41.581 (+43,4% reportado; +3,9% pro forma): Internet 14.101 (+52%), vídeo 16.621 (+39%), comercial 5.920 (+51%); en pro forma crecen Internet y comercial y cae publicidad (−10,9%, sin política).",
        "Clientes: 27,2 m relaciones (+994 k); Internet 23,9 m (+1,3 m); vídeo 17,0 m (−239 k); voz 11,3 m (+234 k). Despliegue de Spectrum pricing and packaging (SPP) en los mercados de TWC y Bright House completado en 1S17 (~60% de la base residencial en SPP); inicio de la conversión all-digital y de la insourcing de call centers.",
        "Adjusted EBITDA 15.301 (+44,5%; margen 36,8%): programación 10.596 (40% de costes; +3.562); costes de servicio 7.235; costes de fusión y reestructuración 351 (−619). Income from operations 4.106 (+67%); D&A 10.588 (+3.681 por los valores razonables de adquisición).",
        "Beneficio neto atribuible 9.895 (BPA diluido 34,09) por un beneficio fiscal de 9.087: la Tax Cuts and Jobs Act (dic-17) remide los pasivos por impuesto diferido (+9.293). Pre-impuestos 1.028; intereses netos 3.090 (+591).",
        "Caja: OCF 11.954 (+3.913); capex 8.681 (+3.356; CPE 3.385 por SPP/all-digital, integración 489); free cash flow 4.093 (+774). Deuda principal 69.003 (+8.967; emisiones 25,3 bn, amortizaciones 16,5 bn; tipo 10 bn de notas CCO y 3 bn de préstamo B).",
        "Retornos: recompras 11.715 (33,4 m acciones) + 1.665 a A/N (4,8 m unidades) y canje de 1,3 m unidades A/N por acciones; acciones en circulación 238,5 m (−11,3%). Plantilla ~94.800. Caja 621.",
    ],
    2016: [
        "Cierre de las adquisiciones de Time Warner Cable (60,5 bn: 143,0 m acciones emitidas, 24,9 bn de deuda asumida) y Bright House (12,2 bn: 10,1 bn en unidades de Charter Holdings a Advance/Newhouse) el 18-may-16, con 5,0 bn de capital de Liberty Broadband; ingresos 29.003 (+197%; pro forma 40.023, +7,0%). Charter pasa a 26,2 m relaciones de clientes en 41 estados (~91.500 empleados).",
        "Pro forma: crecimiento de Internet (+12,3%) y comercial (+12,6%); vídeo +2,3%; Adjusted EBITDA pro forma 14.464 (+11,2%). Reportado: Adjusted EBITDA 10.592; programación 7.034 (38% de costes); costes de fusión y reestructuración 970; costes de transición 156.",
        "Income from operations 2.456 (reexpresado por ASU 2017-07: el beneficio por pensión de 899 —ganancia por curtailment de 675 al congelar los planes de TWC— pasa a resultado financiero). D&A 6.907 (+4.782).",
        "Beneficio neto atribuible 3.522 (BPA diluido 15,94) gracias a un beneficio fiscal de 2.925 por la liberación de la provisión por valoración de activos fiscales diferidos (3.171) tras las transacciones. Intereses netos 2.499; pérdida por extinción de deuda −111; ganancia en instrumentos financieros +89.",
        "Caja: OCF 8.041; capex 5.325 (pro forma 7.545: CPE 2.761, infraestructura 2.009); free cash flow 3.319; pago de las adquisiciones 28.810 (financiado con 22.264 de caja restringida en escrow y 12,3 bn de nueva deuda). Deuda principal 60.036; caja 1.535.",
        "Capital: lanzamiento de SPP en mercados de TWC (sep-16); recompras 1.562 (6,0 m acciones) y 218 a A/N; canje de 1,85 m unidades A/N; acciones en circulación 268,9 m. Patrimonio total pasa de −46 a 50.366.",
    ],
}
