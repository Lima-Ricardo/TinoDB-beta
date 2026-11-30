"""Laboratório fictício "Vitalis Diagnósticos": atendimentos de 2026 (jan–nov).

Fictitious clinical lab "Vitalis Diagnósticos": 2026 visits (Jan–Nov).

Uso / usage:  python gerar_dados.py C:/dados/lab_atendimentos_2026.ndjson
Gera ~29 mil atendimentos (~87 mil exames, ~23 MB). Só usa a biblioteca padrão do Python.
Generates ~29k visits (~87k tests, ~23 MB). Python standard library only.
Todos os nomes, unidades e convênios são inventados. All names are made up.
"""
import json, random, sys, datetime as dt
random.seed(42)
UNIDADES = [("U01","Vitalis Paulista","São Paulo","Capital",1.00),("U02","Vitalis Moema","São Paulo","Capital",0.85),
            ("U03","Vitalis Santo André","Santo André","ABC",0.70),("U04","Vitalis Campinas","Campinas","Interior",0.75),
            ("U05","Vitalis Ribeirão","Ribeirão Preto","Interior",0.55),("U06","Vitalis Santos","Santos","Litoral",0.50)]
CONVENIOS = [("CV1","Particular","Particular",1.00,0.18),("CV2","Saúde Mais","Plano",0.62,0.30),("CV3","VidaPlena","Plano",0.58,0.22),
             ("CV4","Corporativo Alfa","Empresa",0.70,0.12),("CV5","SUS Parceria","Público",0.35,0.13),("CV6","Bem Viver","Plano",0.55,0.05)]
# codigo, nome, setor, preço particular, meta (h), tat médio (h), % crítico, peso
EXAMES = [("HEM","Hemograma completo","Hematologia",38,4,2.6,0.020,30),("GLI","Glicose","Bioquímica",18,4,2.0,0.015,24),
          ("COL","Colesterol total e frações","Bioquímica",45,6,3.5,0.004,18),("TRI","Triglicerídeos","Bioquímica",28,6,3.4,0.003,16),
          ("CRE","Creatinina","Bioquímica",22,4,2.4,0.012,14),("UR1","Urina tipo 1","Urinálise",25,6,3.0,0.006,15),
          ("TSH","TSH","Hormônios",55,24,14.0,0.002,12),("T4L","T4 livre","Hormônios",52,24,14.5,0.002,8),
          ("HBA","Hemoglobina glicada","Bioquímica",48,12,7.0,0.005,10),("VTD","Vitamina D","Hormônios",95,48,26.0,0.001,9),
          ("PCR","Proteína C reativa","Imunologia",42,6,3.2,0.020,8),("DNG","Sorologia dengue NS1","Imunologia",120,8,4.5,0.030,3),
          ("URC","Urocultura","Microbiologia",65,72,50.0,0.010,6),("HEP","Hepatite B (HBsAg)","Imunologia",70,24,15.0,0.004,4),
          ("BHC","Beta-HCG","Hormônios",60,6,3.0,0.001,5),("POT","Potássio","Bioquímica",20,4,2.2,0.035,7),
          ("FER","Ferritina","Bioquímica",58,24,12.0,0.003,6),("COV","RT-PCR respiratório","Biologia Molecular",180,24,18.0,0.015,2)]
FAIXAS = [("0-17",8),("18-29",17),("30-44",26),("45-59",26),("60+",23)]
SAZ = {1:0.92,2:0.95,3:1.10,4:1.12,5:1.02,6:0.96,7:0.98,8:1.04,9:1.03,10:1.06,11:1.00}  # volume por mês
def escolhe(pares): return random.choices([p[0] for p in pares], weights=[p[1] for p in pares])[0]
n = 0
with open(sys.argv[1], "w", encoding="utf-8") as f:
    d = dt.date(2026, 1, 2)
    while d <= dt.date(2026, 11, 27):
        if d.weekday() == 6: d += dt.timedelta(days=1); continue
        sab = d.weekday() == 5
        for u in UNIDADES:
            base = 26 * u[4] * SAZ[d.month] * (0.45 if sab else 1.0) * (1 + 0.004 * (d.timetuple().tm_yday / 30))
            for _ in range(max(1, int(random.gauss(base, base * 0.15)))):
                cv = random.choices(CONVENIOS, weights=[c[4] for c in CONVENIOS])[0]
                dengue = d.month in (3, 4, 5)
                pesos = [e[7] * (6 if e[0] == "DNG" and dengue else 1) * (2.5 if e[0] == "COV" and d.month in (6, 7) else 1) for e in EXAMES]
                qtd = min(len(EXAMES), max(1, int(random.expovariate(1 / 2.4)) + 1))
                escolhidos = set()
                while len(escolhidos) < qtd: escolhidos.add(random.choices(range(len(EXAMES)), weights=pesos)[0])
                itens = []
                pane = u[0] == "U04" and d.month == 7  # analisador de bioquímica parado em Campinas em julho
                for i in sorted(escolhidos):
                    e = EXAMES[i]
                    fator = 1.0 + (0.9 if pane and e[2] == "Bioquímica" else 0) - 0.02 * (d.month - 1) * (u[0] == "U01")
                    tat = round(max(0.5, random.lognormvariate(0, 0.35) * e[5] * fator), 1)
                    recoleta = 1 if random.random() < (0.06 if pane else 0.018 + (0.01 if u[0] == "U06" else 0)) else 0
                    itens.append({"codigo": e[0], "nome": e[1], "setor": e[2], "meta_horas": e[4],
                                  "valor": round(e[3] * cv[3], 2), "tat_horas": tat,
                                  "no_prazo": 1 if tat <= e[4] else 0,
                                  "critico": 1 if random.random() < e[6] else 0, "recoleta": recoleta})
                n += 1
                f.write(json.dumps({"atendimento_id": f"AT-{n:06d}", "data": d.isoformat(),
                    "canal": "Domiciliar" if random.random() < 0.12 else "Unidade",
                    "unidade": {"id": u[0], "nome": u[1], "cidade": u[2], "regiao": u[3]},
                    "convenio": {"id": cv[0], "nome": cv[1], "tipo": cv[2]},
                    "paciente": {"faixa_etaria": escolhe(FAIXAS), "sexo": random.choice("FFFMM")},
                    "exames": itens}, ensure_ascii=False) + "\n")
        d += dt.timedelta(days=1)
print(n, "atendimentos")
