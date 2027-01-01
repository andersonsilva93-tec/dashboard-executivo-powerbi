#!/usr/bin/env python3
"""Dashboard Executivo COMPLETO e funcional (PBIP/PBIR+TMDL).
7 paginas reais: Capa, Visao geral, Vendas, Financeiro, Operacoes, Clientes, Produtos.
Navegacao PageNavigation em todos os itens do menu, LinkedIn WebUrl,
slicers reais (Ano, Regiao, Segmento, Categoria) em todas as paginas internas,
fato de vendas em granularidade de linha (9.994 registros) para os filtros
funcionarem de verdade. Dados: Superstore (Kaggle). Identidade v4 aprovada."""
import csv, json, shutil, uuid, hashlib, collections, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).parent
MARCA = BASE.parent / "marca"
NAME = "Dashboard_Executivo_Anderson"
REPORT = BASE / f"{NAME}.Report"
MODEL = BASE / f"{NAME}.SemanticModel"
SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.2.0/schema.json"
SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
NAVY=(4,18,38); PANEL=(8,32,64); CYAN=(34,211,238); YELLOW=(250,204,21); GREEN=(34,197,94)
AMBER=(245,158,11); BLUE=(37,99,235); TXT=(203,213,225); LINKEDIN="https://www.linkedin.com/in/anderson-eduardo-da-silva-prod"

SEG={"Consumer":"Consumidor","Corporate":"Corporativo","Home Office":"Home Office"}
CAT={"Technology":"Tecnologia","Furniture":"Móveis","Office Supplies":"Material de escritório"}
REG={"Central":"Centro","East":"Leste","South":"Sul","West":"Oeste"}
SHIP={"Standard Class":"Padrão","Second Class":"Segunda classe","First Class":"Primeira classe","Same Day":"Mesmo dia"}
SUB={"Accessories":"Acessórios","Appliances":"Eletrodomésticos","Art":"Arte","Binders":"Fichários","Bookcases":"Estantes",
"Chairs":"Cadeiras","Copiers":"Copiadoras","Envelopes":"Envelopes","Fasteners":"Fixadores","Furnishings":"Mobiliário",
"Labels":"Etiquetas","Machines":"Máquinas","Paper":"Papel","Phones":"Telefones","Storage":"Armazenamento",
"Supplies":"Suprimentos","Tables":"Mesas"}
MESES=["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]

rows=[]
with open(BASE/"dados/Sample-Superstore.csv",encoding="utf-8",errors="replace") as fh:
    for r in csv.DictReader(fh):
        d=datetime.datetime.strptime(r["Order Date"],"%m/%d/%Y").date()
        s=datetime.datetime.strptime(r["Ship Date"],"%m/%d/%Y").date()
        rows.append(dict(pedido=r["Order ID"],data=d,ano=d.year,mes=d.month,
            anomes=f"{MESES[d.month-1]}/{str(d.year)[2:]}",ordem=d.year*100+d.month,
            envio=s,dias=(s-d).days,modo=SHIP.get(r["Ship Mode"],r["Ship Mode"]),
            clienteid=r["Customer ID"],cliente=r["Customer Name"],segmento=SEG[r["Segment"]],
            cidade=r["City"],estado=r["State"],regiao=REG[r["Region"]],
            categoria=CAT[r["Category"]],sub=SUB.get(r["Sub-Category"],r["Sub-Category"]),
            produto=r["Product Name"],receita=float(r["Sales"]),qtd=int(r["Quantity"]),
            desconto=float(r["Discount"]),lucro=float(r["Profit"])))
rev=sum(r["receita"] for r in rows); prof=sum(r["lucro"] for r in rows)
orders=len(set(r["pedido"] for r in rows)); clientes=len(set(r["clienteid"] for r in rows))
print(f"linhas={len(rows)} receita={rev:.2f} lucro={prof:.2f} pedidos={orders} clientes={clientes}")

def vid(s): return hashlib.md5(s.encode()).hexdigest()[:20]
def lit(v): return {"expr":{"Literal":{"Value":v}}}
def color(h): return {"solid":{"color":{"expr":{"Literal":{"Value":f"'{h}'"}}}}}
def field(p,k="Column"): return {k:{"Expression":{"SourceRef":{"Entity":"Vendas"}},"Property":p}}
def proj(p,k="Column"): return {"field":field(p,k),"queryRef":f"Vendas.{p}","nativeQueryRef":p}
def visual(name,vtype,x,y,w,h,z,query=None,objects=None,vco=None):
    v={"visualType":vtype}
    if query: v["query"]={"queryState":query}
    if objects: v["objects"]=objects
    if vco: v["visualContainerObjects"]=vco
    return {"$schema":SCHEMA_VISUAL,"name":name,"position":{"x":x,"y":y,"z":z,"width":w,"height":h,"tabOrder":z},"visual":v}
def write_visual(page,doc):
    d=REPORT/"definition/pages"/page/"visuals"/doc["name"]; d.mkdir(parents=True,exist_ok=True)
    (d/"visual.json").write_text(json.dumps(doc,indent=2,ensure_ascii=False))
TRANSP={"background":[{"properties":{"show":lit("false")}}],"border":[{"properties":{"show":lit("false")}}],
        "title":[{"properties":{"show":lit("false")}}]}

PAGES=[("Capa","401c8a5c23e846fcb78d"),("Visão geral","a1b2c3d4e5f60718293a"),
       ("Vendas",vid("pagina-vendas")),("Financeiro",vid("pagina-financeiro")),
       ("Operações",vid("pagina-operacoes")),("Clientes",vid("pagina-clientes")),
       ("Produtos",vid("pagina-produtos"))]
PID=dict(PAGES); MENU=[p for p,_ in PAGES[1:]]
MENU_Y0=338; MENU_STEP=38; MENU_H=34

def font(s,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p,s)
    except Exception: return ImageFont.load_default()

# layout interno compartilhado
SLICERS=[("Período (ano)","Ano"),("Região","Regiao"),("Segmento","Segmento"),("Categoria","Categoria")]
SL_X=[264,516,768,1020]; SL_W=236
KPI_Y=196; PANEL_Y=[312,524]; PANEL_H=[196,180]; PANEL_X=[(264,764),(780,1256)]

def page_background(path,atual,titulo,subtitulo,kpis,panels):
    W,H=1280,720; img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img)
    d.rounded_rectangle([16,16,236,704],radius=22,fill=PANEL,outline=(30,64,110),width=1)
    foto=Image.open(MARCA/"foto-anderson-perto.png").convert("RGB")
    lado=min(foto.size); foto=foto.crop(((foto.width-lado)//2,0,(foto.width+lado)//2,lado)).resize((92,92))
    img.paste(foto,(80,34)); d.rounded_rectangle([78,32,174,128],radius=14,outline=CYAN,width=3)
    logo=Image.open(MARCA/"logomarca-original.png").convert("RGB"); logo.thumbnail((196,64)); img.paste(logo,(28,138))
    d.text((126,208),"Engenheiro de Produção",font=font(12),fill=YELLOW,anchor="ma")
    d.text((126,226),"especialista em Supply Chain",font=font(11),fill=YELLOW,anchor="ma")
    d.text((126,246),"Soluções industriais com",font=font(11,False),fill=TXT,anchor="ma")
    d.text((126,262),"análise de dados",font=font(11,False),fill=TXT,anchor="ma")
    d.rounded_rectangle([46,284,206,322],radius=19,fill=(10,102,194))
    d.text((126,294),"in  LinkedIn",font=font(16),fill=(255,255,255),anchor="ma")
    for i,t in enumerate(MENU):
        y=MENU_Y0+i*MENU_STEP
        if t==atual:
            d.rounded_rectangle([32,y,220,y+MENU_H],radius=10,fill=(10,47,92),outline=CYAN,width=2)
            d.ellipse([46,y+12,58,y+24],fill=YELLOW)
            d.text((68,y+7),t,font=font(16),fill=(255,255,255))
        else:
            d.ellipse([46,y+13,54,y+21],fill=(100,116,139))
            d.text((68,y+8),t,font=font(14,False),fill=TXT)
    d.text((126,640),"Fonte: Superstore / Kaggle",font=font(11,False),fill=TXT,anchor="ma")
    d.text((126,660),"2014–2017 · valores em US$",font=font(11,False),fill=TXT,anchor="ma")
    d.text((264,20),"ENGENHEIRO DE PRODUÇÃO ESPECIALISTA EM SUPPLY CHAIN",font=font(13),fill=CYAN)
    d.text((264,40),titulo,font=font(34),fill=(255,255,255))
    d.text((264,82),subtitulo,font=font(14,False),fill=TXT)
    d.rounded_rectangle([1024,28,1256,70],radius=21,fill=CYAN)
    d.text((1140,41),"FONTE: KAGGLE",font=font(15),fill=NAVY,anchor="ma")
    for (label,_),x in zip(SLICERS,SL_X):
        d.text((x,112),label,font=font(12),fill=CYAN)
        d.rounded_rectangle([x,128,x+SL_W,178],radius=8,fill=PANEL,outline=(30,64,110),width=1)
    for i,(t,sub,c) in enumerate(kpis):
        x=264+i*252
        d.rounded_rectangle([x,KPI_Y,x+236,KPI_Y+100],radius=14,fill=PANEL,outline=(30,64,110),width=1)
        d.rectangle([x,KPI_Y,x+7,KPI_Y+100],fill=c)
        d.text((x+20,KPI_Y+10),t,font=font(15,False),fill=TXT)
        d.text((x+20,KPI_Y+80),sub,font=font(11),fill=c)
    for idx,(t,sub) in enumerate(panels):
        x0,x1=PANEL_X[idx%2]; y0=PANEL_Y[idx//2]; y1=y0+PANEL_H[idx//2]
        d.rounded_rectangle([x0,y0,x1,y1],radius=14,fill=PANEL,outline=(30,64,110),width=1)
        d.text((x0+18,y0+12),t,font=font(16),fill=(255,255,255))
        d.text((x0+18,y0+36),sub,font=font(11,False),fill=TXT)
    img.save(path)

# ---------- modelo: fato em granularidade de linha ----------
def q(s): return '"'+str(s).replace('"','""')+'"'
COLS=[("Pedido","text","string",None),("DataPedido","date","dateTime","dd/mm/yyyy"),("Ano","Int64.Type","int64","0"),
("MesNumero","Int64.Type","int64","0"),("AnoMes","text","string",None),("AnoMesOrdem","Int64.Type","int64","0"),
("DataEnvio","date","dateTime","dd/mm/yyyy"),("DiasEnvio","Int64.Type","int64","0"),("ModoEnvio","text","string",None),
("ClienteID","text","string",None),("Cliente","text","string",None),("Segmento","text","string",None),
("Cidade","text","string",None),("Estado","text","string",None),("Regiao","text","string",None),
("Categoria","text","string",None),("Subcategoria","text","string",None),("Produto","text","string",None),
("ValorReceita","number","double",'"US$" #,##0.00'),("QuantidadeItens","Int64.Type","int64","#,##0"),
("Desconto","number","double","0%"),("ValorLucro","number","double",'"US$" #,##0.00')]
MEASURES="""\tmeasure Receita = SUM(Vendas[ValorReceita])
\t\tformatString: "US$" #,##0

\tmeasure Lucro = SUM(Vendas[ValorLucro])
\t\tformatString: "US$" #,##0

\tmeasure 'Margem %' = DIVIDE([Lucro], [Receita])
\t\tformatString: 0.0%

\tmeasure Pedidos = DISTINCTCOUNT(Vendas[Pedido])
\t\tformatString: #,##0

\tmeasure Clientes = DISTINCTCOUNT(Vendas[ClienteID])
\t\tformatString: #,##0

\tmeasure 'Ticket médio' = DIVIDE([Receita], [Pedidos])
\t\tformatString: "US$" #,##0

\tmeasure Quantidade = SUM(Vendas[QuantidadeItens])
\t\tformatString: #,##0

\tmeasure 'Desconto médio' = AVERAGE(Vendas[Desconto])
\t\tformatString: 0.0%

\tmeasure 'Tempo médio de envio' = AVERAGE(Vendas[DiasEnvio])
\t\tformatString: 0.0" dias"

\tmeasure 'Receita por cliente' = DIVIDE([Receita], [Clientes])
\t\tformatString: "US$" #,##0

"""
def m_row(r):
    return "{"+", ".join([q(r["pedido"]),f"#date({r['data'].year},{r['data'].month},{r['data'].day})",
        str(r["ano"]),str(r["mes"]),q(r["anomes"]),str(r["ordem"]),
        f"#date({r['envio'].year},{r['envio'].month},{r['envio'].day})",str(r["dias"]),q(r["modo"]),
        q(r["clienteid"]),q(r["cliente"]),q(r["segmento"]),q(r["cidade"]),q(r["estado"]),q(r["regiao"]),
        q(r["categoria"]),q(r["sub"]),q(r["produto"]),f"{r['receita']:.4f}",str(r["qtd"]),
        f"{r['desconto']:.4f}",f"{r['lucro']:.4f}"])+"}"
def build_model():
    if MODEL.exists(): shutil.rmtree(MODEL)
    (MODEL/"definition/tables").mkdir(parents=True)
    (MODEL/"definition.pbism").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json","version":"4.2","settings":{}},indent=2))
    (MODEL/".platform").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.1.0/schema.json","metadata":{"type":"SemanticModel","displayName":NAME},"config":{"version":"2.0","logicalId":str(uuid.uuid4())}},indent=2))
    (MODEL/"definition/database.tmdl").write_text("database\n\tcompatibilityLevel: 1604\n")
    (MODEL/"definition/model.tmdl").write_text("model Model\n\tculture: pt-BR\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tsourceQueryCulture: pt-BR\n\nref table Vendas\n")
    out=["table Vendas","",MEASURES]
    for cname,mtype,dtype,fmt in COLS:
        out+=[f"\tcolumn {cname}",f"\t\tdataType: {dtype}"]
        if fmt: out.append(f"\t\tformatString: {fmt}")
        if cname=="AnoMes": out.append("\t\tsortByColumn: AnoMesOrdem")
        out+=[f"\t\tsourceColumn: {cname}",""]
    types=", ".join(f"{c[0]}={c[1]}" for c in COLS)
    body=",\n\t\t\t\t".join(m_row(r) for r in rows)
    src=("let\n\t\t\t\tFonte = #table(type table ["+types+"], {\n\t\t\t\t"+body+"\n\t\t\t\t})\n\t\t\tin\n\t\t\t\tFonte")
    out+=["\tpartition Vendas = m","\t\tmode: import","\t\tsource =","\t\t\t"+src.replace("\n","\n\t\t\t"),""]
    (MODEL/"definition/tables/Vendas.tmdl").write_text("\n".join(out))

# ---------- visuais ----------
def hotspot(seed,x,y,w,h,link,z=400):
    vco=dict(TRANSP); vco["visualLink"]=[{"properties":link}]
    return visual(vid(seed),"shape",x,y,w,h,z,
        objects={"shape":[{"properties":{"tileShape":lit("'rectangle'")}}],
                 "fill":[{"properties":{"show":lit("false")}}],
                 "outline":[{"properties":{"show":lit("false")}}]},vco=vco)
def nav_link(page): return {"show":lit("true"),"type":lit("'PageNavigation'"),"navigationSection":lit(f"'{PID[page]}'")}
def web_link(): return {"show":lit("true"),"type":lit("'WebUrl'"),"webUrl":lit(f"'{LINKEDIN}'")}
AXIS={"labelColor":color("#CBD5E1"),"fontSize":lit("10D")}
def chart(seed,vtype,x,y,w,h,cat,measures,fill="#22D3EE"):
    if vtype=="donutChart":
        objs={"legend":[{"properties":{"show":lit("true"),"labelColor":color("#FFFFFF")}}],
              "labels":[{"properties":{"show":lit("true"),"color":color("#FFFFFF"),"fontSize":lit("10D")}}]}
    else:
        objs={"dataPoint":[{"properties":{"fill":color(fill)}}],
              "categoryAxis":[{"properties":AXIS}],
              "valueAxis":[{"properties":dict(AXIS,showAxisTitle=lit("false"))}],
              "legend":[{"properties":{"show":lit("true"),"labelColor":color("#FFFFFF")}}] if len(measures)>1 else [{"properties":{"show":lit("false")}}],
              "labels":[{"properties":{"show":lit("false")}}]}
    return visual(vid(seed),vtype,x,y,w,h,300,
        query={"Category":{"projections":[proj(cat)]},
               "Y":{"projections":[proj(m,"Measure") for m in measures]}},
        objects=objs,vco=TRANSP)
def table(seed,x,y,w,h,cols):
    return visual(vid(seed),"tableEx",x,y,w,h,300,
        query={"Values":{"projections":[proj(c,k) for c,k in cols]}},
        objects={"columnHeaders":[{"properties":{"fontColor":color("#FFFFFF"),"backColor":color("#0B2A4A"),"fontSize":lit("11D")}}],
                 "values":[{"properties":{"fontColor":color("#FFFFFF"),"backColorPrimary":color("#082040"),
                     "backColorSecondary":color("#0B2A4A"),"fontSize":lit("11D")}}]},vco=TRANSP)
# Auditoria KPI: quadro 236x100, valor em x+14 com 214px uteis a 19pt
# (a 20pt/196px o sufixo de "US$ 286,4 Mil" truncava com reticencias).
# Unidades fixas (sem auto-abreviacao desproporcional do Service):
# Receita US$ 2,30 Mi | Lucro US$ 286,4 mil | demais valor cheio.
# Percentuais com labelPrecision=1 (12,5% / 15,6%): sem isso o Service
# ignora a casa decimal do formatString e mostra 12% / 16%.
# Geometria vertical definitiva (quadro 236x100 em KPI_Y):
# titulo do fundo em +10 (15px, base ~+27) e rotulo descritivo em +80
# (11px, base ~+93). O cardVisual ocupa +29..+77 (altura 48): a linha do
# valor 19pt (~25px de corpo, ~30px de linha) fica centrada com folga de
# ~8px acima/abaixo dentro da caixa, sem tocar titulo nem rotulo.
# Causa do corte anterior: o cardVisual mantem margens externas e padding
# internos por padrao, que deslocam o valor ~10px para baixo e comem a
# altura util em caixas apertadas. Por isso o objeto "layout" (entrada
# "default") zera margens externas e paddingUniform, e o padding do
# container tambem vai a zero. Rotulo de categoria desligado nas entradas
# com e sem seletor; titulo/fundo/borda do container desligados (TRANSP).
# Com margem esquerda zero, o texto comeca no x do visual: x+14 com
# 214px uteis (8px de respiro ate a borda direita do quadro de 236).
CARD_UNITS={"Receita":(1000000,2),"Lucro":(1000,1),
            "Margem %":(1,1),"Desconto médio":(1,1)}
def card(seed,x,measure):
    units,prec=CARD_UNITS.get(measure,(1,0))
    zero=lit("0L")
    vco=dict(TRANSP)
    vco["padding"]=[{"properties":{"top":zero,"bottom":zero,"left":zero,"right":zero}}]
    return visual(vid(seed),"cardVisual",x+14,KPI_Y+29,214,48,300,
        query={"Data":{"projections":[proj(measure,"Measure")]}},
        objects={"value":[{"properties":{"fontSize":lit("19D"),"fontColor":color("#FFFFFF"),"bold":lit("true"),
                        "labelDisplayUnits":lit(f"{units}D"),"labelPrecision":lit(f"{prec}D")}}],
                 "label":[{"properties":{"show":lit("false")}},
                          {"properties":{"show":lit("false")},"selector":{"id":"default"}}],
                 "layout":[{"properties":{"topOuterMargin":zero,"bottomOuterMargin":zero,
                        "leftOuterMargin":zero,"rightOuterMargin":zero,
                        "paddingUniform":zero},"selector":{"id":"default"}}],
                 "fillCustom":[{"properties":{"show":lit("false")}}],
                 "outline":[{"properties":{"show":lit("false")}}]},vco=vco)
def slicer(seed,x,col):
    doc=visual(vid(seed),"slicer",x,129,SL_W,48,350,
        query={"Values":{"projections":[dict(proj(col),active=True)]}},
        objects={"data":[{"properties":{"mode":lit("'Dropdown'")}}],
                 "header":[{"properties":{"show":lit("false")}}],
                 "items":[{"properties":{"fontColor":color("#FFFFFF"),"background":color("#0B2A4A")}}],
                 "general":[{"properties":{}}]},
        vco={"background":[{"properties":{"show":lit("true"),"color":color("#082040"),"transparency":lit("0D")}}],
             "border":[{"properties":{"show":lit("false")}}],"title":[{"properties":{"show":lit("false")}}]})
    doc["visual"]["syncGroup"]={"groupName":f"filtro-{col}","fieldChanges":True,"filterChanges":True}
    return doc
def panel_visual(page,idx,seed,spec):
    x0,x1=PANEL_X[idx%2]; y0=PANEL_Y[idx//2]; h=PANEL_H[idx//2]
    x,y,w,hh=x0+16,y0+58,(x1-x0)-32,h-70
    if spec[0]=="table": doc=table(seed,x,y,w,hh,spec[1])
    else: doc=chart(seed,spec[0],x,y,w,hh,spec[1],spec[2],spec[3] if len(spec)>3 else "#22D3EE")
    write_visual(PID[page],doc)

C=collections.Counter()
SECOES={
"Visão geral":dict(titulo="Dashboard Executivo",sub="Vendas reais · Superstore / Kaggle · 2014–2017",
  kpis=[("Receita","Receita","soma das vendas filtradas",CYAN),("Margem","Margem %","lucro ÷ receita",GREEN),
        ("Ticket médio","Ticket médio","receita ÷ pedidos",YELLOW),("Pedidos","Pedidos","pedidos distintos",BLUE)],
  panels=[("Receita ao longo do tempo","mensal · 2014–2017",("areaChart","AnoMes",["Receita"])),
          ("Participação por segmento","canal de cliente · receita",("donutChart","Segmento",["Receita"])),
          ("Receita por categoria","no filtro selecionado",("barChart","Categoria",["Receita"],"#FACC15")),
          ("Top produtos","receita por produto",("barChart","Produto",["Receita"],"#22C55E"))]),
"Vendas":dict(titulo="Vendas",sub="Receita e pedidos no tempo, por região e segmento",
  kpis=[("Receita","Receita","soma das vendas filtradas",CYAN),("Pedidos","Pedidos","pedidos distintos",BLUE),
        ("Ticket médio","Ticket médio","receita ÷ pedidos",YELLOW),("Quantidade","Quantidade","itens vendidos",GREEN)],
  panels=[("Receita e pedidos no tempo","mensal · 2014–2017",("lineChart","AnoMes",["Receita","Pedidos"])),
          ("Receita por região","Centro · Leste · Sul · Oeste",("barChart","Regiao",["Receita"],"#FACC15")),
          ("Receita por estado","todos os estados da base",("barChart","Estado",["Receita"],"#22C55E")),
          ("Detalhe por segmento","receita · pedidos · ticket",("table",[("Segmento","Column"),("Receita","Measure"),("Pedidos","Measure"),("Ticket médio","Measure")]))]),
"Financeiro":dict(titulo="Financeiro",sub="Lucro, margem e desconto por categoria e no tempo",
  kpis=[("Lucro","Lucro","soma do lucro filtrado",GREEN),("Margem","Margem %","lucro ÷ receita",CYAN),
        ("Receita","Receita","soma das vendas filtradas",BLUE),("Desconto médio","Desconto médio","média por linha de venda",AMBER)],
  panels=[("Receita vs lucro no tempo","mensal · 2014–2017",("lineChart","AnoMes",["Receita","Lucro"])),
          ("Lucro por categoria","no filtro selecionado",("barChart","Categoria",["Lucro"],"#22C55E")),
          ("Lucro por subcategoria","todas as subcategorias",("barChart","Subcategoria",["Lucro"],"#FACC15")),
          ("Margem por categoria","receita · lucro · margem",("table",[("Categoria","Column"),("Receita","Measure"),("Lucro","Measure"),("Margem %","Measure"),("Desconto médio","Measure")]))]),
"Operações":dict(titulo="Operações",sub="Envios, prazos e volume por região",
  kpis=[("Pedidos","Pedidos","pedidos distintos",BLUE),("Tempo médio de envio","Tempo médio de envio","dias entre pedido e envio",CYAN),
        ("Quantidade","Quantidade","itens vendidos",GREEN),("Clientes","Clientes","clientes distintos",YELLOW)],
  panels=[("Pedidos por modo de envio","padrão · classes · mesmo dia",("barChart","ModoEnvio",["Pedidos"],"#FACC15")),
          ("Tempo médio de envio por modo","dias",("barChart","ModoEnvio",["Tempo médio de envio"],"#22C55E")),
          ("Pedidos por região","Centro · Leste · Sul · Oeste",("donutChart","Regiao",["Pedidos"])),
          ("Operação por região","pedidos · itens · prazo médio",("table",[("Regiao","Column"),("Pedidos","Measure"),("Quantidade","Measure"),("Tempo médio de envio","Measure")]))]),
"Clientes":dict(titulo="Clientes",sub="Base de clientes, segmentos e principais compradores",
  kpis=[("Clientes","Clientes","clientes distintos",YELLOW),("Receita por cliente","Receita por cliente","receita ÷ clientes",CYAN),
        ("Ticket médio","Ticket médio","receita ÷ pedidos",BLUE),("Pedidos","Pedidos","pedidos distintos",GREEN)],
  panels=[("Receita por segmento","canal de cliente",("donutChart","Segmento",["Receita"])),
          ("Ticket médio por segmento","receita ÷ pedidos",("barChart","Segmento",["Ticket médio"],"#FACC15")),
          ("Clientes por região","clientes distintos",("barChart","Regiao",["Clientes"],"#22C55E")),
          ("Top clientes","receita · pedidos · ticket",("table",[("Cliente","Column"),("Receita","Measure"),("Pedidos","Measure"),("Ticket médio","Measure")]))]),
"Produtos":dict(titulo="Produtos",sub="Categorias, subcategorias e produtos líderes",
  kpis=[("Receita","Receita","soma das vendas filtradas",CYAN),("Lucro","Lucro","soma do lucro filtrado",GREEN),
        ("Quantidade","Quantidade","itens vendidos",YELLOW),("Margem","Margem %","lucro ÷ receita",BLUE)],
  panels=[("Receita por categoria","no filtro selecionado",("barChart","Categoria",["Receita"],"#FACC15")),
          ("Lucro por subcategoria","todas as subcategorias",("barChart","Subcategoria",["Lucro"],"#22C55E")),
          ("Quantidade por categoria","itens vendidos",("barChart","Categoria",["Quantidade"])),
          ("Top produtos","receita · lucro · itens",("table",[("Produto","Column"),("Receita","Measure"),("Lucro","Measure"),("Quantidade","Measure")]))]),
}

def build_report():
    rr=REPORT/"StaticResources/RegisteredResources"; rr.mkdir(parents=True,exist_ok=True)
    shutil.copy(MARCA/"capa-marca-anderson-eduardo-animada-otimizada.gif",rr/"capa-animada.gif")
    theme={"name":"tema-anderson.json","dataColors":["#22D3EE","#FACC15","#22C55E","#2563EB","#F59E0B","#94A3B8"],
           "background":"#041226","foreground":"#FFFFFF","tableAccent":"#22D3EE",
           "textClasses":{"label":{"fontFace":"Segoe UI","color":"#CBD5E1"},"title":{"fontFace":"Segoe UI Semibold","color":"#FFFFFF"}}}
    (rr/"tema-anderson.json").write_text(json.dumps(theme,indent=2))
    fundos=[]
    for nome in MENU:
        cfg=SECOES[nome]; arq=f"fundo-{vid(nome)[:8]}.png"
        page_background(rr/arq,nome,cfg["titulo"],cfg["sub"],
                        [(k[0],k[2],k[3]) for k in cfg["kpis"]],
                        [(p[0],p[1]) for p in cfg["panels"]])
        fundos.append((nome,arq))
    # remove fundo antigo decorativo
    old=rr/"visao-geral-fundo.png"
    if old.exists(): old.unlink()
    report=json.loads((REPORT/"definition/report.json").read_text())
    report["themeCollection"]["customTheme"]={"name":"tema-anderson.json","reportVersionAtImport":{"visual":"2.11.0","report":"3.4.0","page":"2.3.1"},"type":"RegisteredResources"}
    report["resourcePackages"]=[p for p in report["resourcePackages"] if p["name"]!="RegisteredResources"]
    items=[{"name":"tema-anderson.json","path":"tema-anderson.json","type":"CustomTheme"},
           {"name":"capa-animada.gif","path":"capa-animada.gif","type":"Image"}]
    for nome,arq in fundos: items.append({"name":arq,"path":arq,"type":"Image"})
    report["resourcePackages"].append({"name":"RegisteredResources","type":"RegisteredResources","items":items})
    (REPORT/"definition/report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
    pages_dir=REPORT/"definition/pages"
    # limpa paginas internas antigas (mantem estrutura da capa)
    for d in pages_dir.iterdir():
        if d.is_dir() and d.name!=CAPA_ID: shutil.rmtree(d)
    (pages_dir/"pages.json").write_text(json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json",
         "pageOrder":[p for _,p in PAGES],"activePageName":CAPA_ID},indent=2))
    capa=json.loads((pages_dir/CAPA_ID/"page.json").read_text()); capa["displayName"]="Capa"
    capa["width"]=1280; capa["height"]=720
    capa["objects"]={"background":[{"properties":{
        "image":{"image":{"name":lit("'capa-animada.gif'"),
            "url":{"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":"capa-animada.gif"}}},
            "scaling":lit("'Fill'")}},
        "transparency":lit("0D")}}]}
    (pages_dir/CAPA_ID/"page.json").write_text(json.dumps(capa,indent=2,ensure_ascii=False))
    capa_vis=pages_dir/CAPA_ID/"visuals"
    if capa_vis.exists(): shutil.rmtree(capa_vis)
    write_visual(CAPA_ID,visual(vid("capa-gif"),"image",0,0,1280,720,100,
        objects={"general":[{"properties":{"imageUrl":{"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":"capa-animada.gif"}}}}}],
                 "imageScaling":[{"properties":{"imageScalingType":lit("'Fill'")}}]},vco=TRANSP))
    write_visual(CAPA_ID,hotspot("iniciar",840,609,267,67,nav_link("Visão geral")))
    write_visual(CAPA_ID,hotspot("linkedin-capa",487,623,200,47,web_link()))
    fundo=dict(fundos)
    for nome in MENU:
        cfg=SECOES[nome]; pid=PID[nome]; pdir=pages_dir/pid; pdir.mkdir(parents=True,exist_ok=True)
        (pdir/"page.json").write_text(json.dumps({
            "$schema":SCHEMA_PAGE,"name":pid,"displayName":nome,"displayOption":"FitToPage","height":720,"width":1280,
            "objects":{"background":[{"properties":{
                "image":{"image":{"name":lit(f"'{fundo[nome]}'"),
                    "url":{"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":fundo[nome]}}},
                    "scaling":lit("'Fill'")}},
                "transparency":lit("0D")}}]}},indent=2,ensure_ascii=False))
        for i,destino in enumerate(MENU):
            write_visual(pid,hotspot(f"nav-{nome}-{destino}",32,MENU_Y0+i*MENU_STEP,188,MENU_H,nav_link(destino)))
        write_visual(pid,hotspot(f"linkedin-{nome}",46,284,160,38,web_link()))
        for (label,col),x in zip(SLICERS,SL_X):
            write_visual(pid,slicer(f"slicer-{nome}-{col}",x,col))
        for i,k in enumerate(cfg["kpis"]):
            write_visual(pid,card(f"card-{nome}-{k[1]}",264+i*252,k[1]))
        for idx,p in enumerate(cfg["panels"]):
            panel_visual(nome,idx,f"painel-{nome}-{idx}",p[2])

CAPA_ID=PID["Capa"]
if __name__=="__main__":
    build_model(); build_report()
    print("OK 7 paginas:", [p for p,_ in PAGES])
