#!/usr/bin/env python3
"""Dashboard Executivo NOVO (PBIP/PBIR+TMDL) do zero.
Design: representacao executiva preparada por Robin, adaptada ao tema aprovado
(azul-marinho, ciano, amarelo, foto, logomarca, LinkedIn, frase de marca).
Dados: Superstore (Kaggle, vivek468/superstore-dataset-final), vendas reais da base.
Sem Olist/logistica, sem clonar projeto existente."""
import csv, json, shutil, uuid, hashlib, collections, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).parent
MARCA = BASE.parent / "marca"
NAME = "Dashboard_Executivo_Anderson"
REPORT = BASE / f"{NAME}.Report"
MODEL = BASE / f"{NAME}.SemanticModel"
CAPA_ID = "401c8a5c23e846fcb78d"   # pagina do scaffold greenfield
MAIN_ID = "a1b2c3d4e5f60718293a"
SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.2.0/schema.json"
SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
NAVY=(4,18,38); PANEL=(8,32,64); CYAN=(34,211,238); YELLOW=(250,204,21); GREEN=(34,197,94); AMBER=(245,158,11); BLUE=(37,99,235); TXT=(203,213,225)

# ---------- dados reais Superstore/Kaggle ----------
rows=[]
with open(BASE/"dados/Sample-Superstore.csv",encoding="utf-8",errors="replace") as fh:
    for r in csv.DictReader(fh):
        r["Sales"]=float(r["Sales"]); r["Profit"]=float(r["Profit"]); r["Quantity"]=int(r["Quantity"])
        r["d"]=datetime.datetime.strptime(r["Order Date"],"%m/%d/%Y")
        rows.append(r)
def agg(rs):
    rev=sum(r["Sales"] for r in rs); prof=sum(r["Profit"] for r in rs)
    orders=len(set(r["Order ID"] for r in rs))
    return dict(rev=rev,prof=prof,margin=prof/rev,orders=orders,ticket=rev/orders)
ALL=agg(rows); Y17=agg([r for r in rows if r["d"].year==2017]); Y16=agg([r for r in rows if r["d"].year==2016])
MESES=["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]
mensal=[(MESES[m-1],sum(r["Sales"] for r in rows if r["d"].year==2017 and r["d"].month==m)) for m in range(1,13)]
SEG={"Consumer":"Consumidor","Corporate":"Corporativo","Home Office":"Home Office"}
CAT={"Technology":"Tecnologia","Furniture":"Móveis","Office Supplies":"Material de escritório"}
def group(key,labels):
    c=collections.Counter()
    for r in rows: c[labels[r[key]]]+=r["Sales"]
    return c.most_common()
segmento=group("Segment",SEG); categoria=group("Category",CAT)
prod=collections.Counter()
for r in rows: prod[r["Product Name"]]+=r["Sales"]
top=prod.most_common(5)
KPIS={"fonte":"Superstore Dataset (Kaggle) — vivek468/superstore-dataset-final",
 "url":"https://www.kaggle.com/datasets/vivek468/superstore-dataset-final",
 "linhas":len(rows),"periodo":[str(min(r["d"] for r in rows).date()),str(max(r["d"] for r in rows).date())],
 "receita_usd":round(ALL["rev"],2),"lucro_usd":round(ALL["prof"],2),"margem":round(ALL["margin"],6),
 "pedidos":ALL["orders"],"ticket_medio_usd":round(ALL["ticket"],2),
 "clientes":len(set(r["Customer ID"] for r in rows)),
 "receita_2017_usd":round(Y17["rev"],2),"receita_2016_usd":round(Y16["rev"],2),
 "crescimento_receita_2017_vs_2016":round(Y17["rev"]/Y16["rev"]-1,6),
 "mensal_2017":[{"mes":m,"receita":round(v,2)} for m,v in mensal],
 "segmento":[{"segmento":k,"receita":round(v,2),"participacao":round(v/ALL["rev"],6)} for k,v in segmento],
 "categoria":[{"categoria":k,"receita":round(v,2)} for k,v in categoria],
 "top_produtos":[{"produto":k,"receita":round(v,2)} for k,v in top]}
(BASE/"dados/kpis-vendas.json").write_text(json.dumps(KPIS,indent=2,ensure_ascii=False))

def vid(s): return hashlib.md5(s.encode()).hexdigest()[:20]
def lit(v): return {"expr":{"Literal":{"Value":v}}}
def color(h): return {"solid":{"color":{"expr":{"Literal":{"Value":f"'{h}'"}}}}}
def field(t,p,k="Column"): return {k:{"Expression":{"SourceRef":{"Entity":t}},"Property":p}}
def proj(t,p,k="Column"): return {"field":field(t,p,k),"queryRef":f"{t}.{p}","nativeQueryRef":p}
def visual(name,vtype,x,y,w,h,z,query=None,objects=None,vco=None):
    v={"visualType":vtype}
    if query: v["query"]={"queryState":query}
    if objects: v["objects"]=objects
    if vco: v["visualContainerObjects"]=vco
    return {"$schema":SCHEMA_VISUAL,"name":name,"position":{"x":x,"y":y,"z":z,"width":w,"height":h,"tabOrder":z},"visual":v}
def write_visual(page,doc):
    d=REPORT/"definition/pages"/page/"visuals"/doc["name"]; d.mkdir(parents=True,exist_ok=True)
    (d/"visual.json").write_text(json.dumps(doc,indent=2,ensure_ascii=False))
TRANSP={"background":[{"properties":{"show":lit("false")}}],"border":[{"properties":{"show":lit("false")}}],"title":[{"properties":{"show":lit("false")}}]}

def font(s,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p,s)
    except Exception: return ImageFont.load_default()
def brl(v): return f"{v:,.0f}".replace(",",".")
def pct(v,dec=1): return f"{v*100:.{dec}f}%".replace(".",",")

def main_background(path):
    W,H=1280,720; img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img)
    # sidebar no tema aprovado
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
    d.rounded_rectangle([32,338,220,378],radius=10,fill=(10,47,92),outline=CYAN,width=2)
    d.ellipse([46,352,58,364],fill=YELLOW); d.text((68,348),"Visão geral",font=font(16),fill=(255,255,255))
    for i,t in enumerate(["Vendas","Financeiro","Operações","Clientes","Produtos"]):
        y=392+i*38; d.ellipse([46,y+6,54,y+14],fill=(100,116,139)); d.text((68,y),t,font=font(14,False),fill=TXT)
    d.rounded_rectangle([32,592,220,692],radius=12,fill=NAVY,outline=(30,64,110),width=1)
    d.text((46,602),"Filtros",font=font(15),fill=(255,255,255))
    for i,t in enumerate(["Período: 2014–2017","Região: Todas","Segmento: Todos"]):
        y=630+i*22; d.text((46,y),t,font=font(11,False),fill=CYAN)
    # cabecalho
    d.text((264,24),"ENGENHEIRO DE PRODUÇÃO ESPECIALISTA EM SUPPLY CHAIN",font=font(13),fill=CYAN)
    d.text((264,46),"Dashboard Executivo",font=font(38),fill=(255,255,255))
    d.text((264,94),"Vendas reais · Superstore / Kaggle · 2014–2017",font=font(15,False),fill=TXT)
    d.rounded_rectangle([1024,34,1256,78],radius=22,fill=CYAN)
    d.text((1140,47),"FONTE: KAGGLE",font=font(15),fill=NAVY,anchor="ma")
    # KPI panels (layout da representacao, cores do tema)
    drec=Y17["rev"]/Y16["rev"]-1; dmar=(Y17["margin"]-Y16["margin"])*100; dtic=Y17["ticket"]/Y16["ticket"]-1
    kpis=[("Receita",f"2017 vs 2016: {pct(drec)}",CYAN),("Margem",f"{dmar:+.1f} p.p. em 2017".replace(".",","),GREEN),
          ("Ticket médio",f"2017 vs 2016: {pct(dtic)}",YELLOW),("Pedidos",f"{brl(KPIS['clientes'])} clientes",BLUE)]
    for i,(t,sub,c) in enumerate(kpis):
        x=264+i*252
        d.rounded_rectangle([x,126,x+236,232],radius=14,fill=PANEL,outline=(30,64,110),width=1)
        d.rectangle([x,126,x+7,232],fill=c)
        d.text((x+20,140),t,font=font(15,False),fill=TXT)
        d.text((x+20,202),sub,font=font(12),fill=c)
    panels=[(264,248,764,470,"Receita ao longo do tempo","2017 · mensal"),
            (780,248,1256,470,"Participação por segmento","canal de cliente · receita"),
            (264,486,764,704,"Receita por categoria","2014–2017"),
            (780,486,1256,704,"Top produtos","receita 2014–2017 (US$)")]
    for x0,y0,x1,y1,t,sub in panels:
        d.rounded_rectangle([x0,y0,x1,y1],radius=14,fill=PANEL,outline=(30,64,110),width=1)
        d.text((x0+18,y0+14),t,font=font(17),fill=(255,255,255))
        d.text((x0+18,y0+40),sub,font=font(12,False),fill=TXT)
    img.save(path)

# ---------- modelo semantico novo ----------
def m_table(cols,rows_):
    types=", ".join(f"{c[0]}={c[1]}" for c in cols)
    body=",\n\t\t\t\t".join("{"+", ".join(r)+"}" for r in rows_)
    return "let\n\t\t\t\tFonte = #table(type table ["+types+"], {\n\t\t\t\t"+body+"\n\t\t\t\t})\n\t\t\tin\n\t\t\t\tFonte"
def tmdl_table(name,cols,rows_,measures=""):
    out=[f"table {name}",""]
    if measures: out.append(measures)
    for cname,mtype,dtype,fmt in cols:
        out+=[f"\tcolumn {cname}",f"\t\tdataType: {dtype}"]
        if fmt: out.append(f"\t\tformatString: {fmt}")
        out+=[f"\t\tsourceColumn: {cname}",""]
    out+=[f"\tpartition {name} = m","\t\tmode: import","\t\tsource =","\t\t\t"+m_table(cols,rows_).replace("\n","\n\t\t\t"),""]
    return "\n".join(out)
def q(s): return '"'+s.replace('"','""')+'"'
def build_model():
    if MODEL.exists(): shutil.rmtree(MODEL)
    (MODEL/"definition/tables").mkdir(parents=True)
    (MODEL/"definition.pbism").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json","version":"4.2","settings":{}},indent=2))
    (MODEL/".platform").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.1.0/schema.json","metadata":{"type":"SemanticModel","displayName":NAME},"config":{"version":"2.0","logicalId":str(uuid.uuid4())}},indent=2))
    (MODEL/"definition/database.tmdl").write_text("database\n\tcompatibilityLevel: 1604\n")
    tables=["KPIs","Mensal","Segmento","Categoria","Produto"]
    (MODEL/"definition/model.tmdl").write_text("model Model\n\tculture: pt-BR\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tsourceQueryCulture: pt-BR\n\n"+"".join(f"ref table {t}\n" for t in tables))
    measures=f"""\tmeasure Receita = {ALL['rev']:.2f}
\t\tformatString: "US$" #,##0

\tmeasure Margem = {ALL['margin']:.6f}
\t\tformatString: 0.0%

\tmeasure 'Ticket médio' = {ALL['ticket']:.2f}
\t\tformatString: "US$" #,##0

\tmeasure Pedidos = {ALL['orders']}
\t\tformatString: #,##0

"""
    (MODEL/"definition/tables/KPIs.tmdl").write_text(tmdl_table("KPIs",[("Indicador","text","string",None)],[['"Dashboard Executivo — Superstore/Kaggle"']],measures))
    (MODEL/"definition/tables/Mensal.tmdl").write_text(tmdl_table("Mensal",
        [("Mes","text","string",None),("Ordem","Int64.Type","int64","0"),("Receita","number","double",'"US$" #,##0')],
        [[q(m),str(i+1),f"{v:.2f}"] for i,(m,v) in enumerate(mensal)],
        "\tmeasure 'Receita mensal' = SUM(Mensal[Receita])\n\t\tformatString: \"US$\" #,##0\n\n"))
    (MODEL/"definition/tables/Segmento.tmdl").write_text(tmdl_table("Segmento",
        [("Segmento","text","string",None),("Receita","number","double",'"US$" #,##0')],
        [[q(k),f"{v:.2f}"] for k,v in segmento],
        "\tmeasure 'Receita por segmento' = SUM(Segmento[Receita])\n\t\tformatString: \"US$\" #,##0\n\n"))
    (MODEL/"definition/tables/Categoria.tmdl").write_text(tmdl_table("Categoria",
        [("Categoria","text","string",None),("Receita","number","double",'"US$" #,##0')],
        [[q(k),f"{v:.2f}"] for k,v in categoria],
        "\tmeasure 'Receita por categoria' = SUM(Categoria[Receita])\n\t\tformatString: \"US$\" #,##0\n\n"))
    (MODEL/"definition/tables/Produto.tmdl").write_text(tmdl_table("Produto",
        [("Produto","text","string",None),("Receita","number","double",'"US$" #,##0')],
        [[q(k),f"{v:.2f}"] for k,v in top],
        "\tmeasure 'Receita por produto' = SUM(Produto[Receita])\n\t\tformatString: \"US$\" #,##0\n\n"))

# ---------- relatorio novo ----------
def build_report():
    rr=REPORT/"StaticResources/RegisteredResources"; rr.mkdir(parents=True,exist_ok=True)
    shutil.copy(MARCA/"capa-marca-anderson-eduardo-animada-otimizada.gif",rr/"capa-animada.gif")
    main_background(rr/"visao-geral-fundo.png")
    theme={"name":"tema-anderson.json","dataColors":["#22D3EE","#FACC15","#22C55E","#2563EB","#F59E0B","#94A3B8"],
           "background":"#041226","foreground":"#FFFFFF","tableAccent":"#22D3EE",
           "textClasses":{"label":{"fontFace":"Segoe UI","color":"#CBD5E1"},"title":{"fontFace":"Segoe UI Semibold","color":"#FFFFFF"}}}
    (rr/"tema-anderson.json").write_text(json.dumps(theme,indent=2))
    report=json.loads((REPORT/"definition/report.json").read_text())
    report["themeCollection"]["customTheme"]={"name":"tema-anderson.json","reportVersionAtImport":{"visual":"2.11.0","report":"3.4.0","page":"2.3.1"},"type":"RegisteredResources"}
    report["resourcePackages"]=[p for p in report["resourcePackages"] if p["name"]!="RegisteredResources"]
    report["resourcePackages"].append({"name":"RegisteredResources","type":"RegisteredResources","items":[
        {"name":"tema-anderson.json","path":"tema-anderson.json","type":"CustomTheme"},
        {"name":"capa-animada","path":"capa-animada.gif","type":"Image"},
        {"name":"visao-geral-fundo","path":"visao-geral-fundo.png","type":"Image"}]})
    (REPORT/"definition/report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
    (REPORT/"definition/pages/pages.json").write_text(json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json",
         "pageOrder":[CAPA_ID,MAIN_ID],"activePageName":CAPA_ID},indent=2))
    # capa displayName
    capa=json.loads((REPORT/"definition/pages"/CAPA_ID/"page.json").read_text()); capa["displayName"]="Capa"
    capa["width"]=1280; capa["height"]=720
    (REPORT/"definition/pages"/CAPA_ID/"page.json").write_text(json.dumps(capa,indent=2,ensure_ascii=False))
    main_dir=REPORT/"definition/pages"/MAIN_ID; main_dir.mkdir(parents=True,exist_ok=True)
    (main_dir/"page.json").write_text(json.dumps({
        "$schema":SCHEMA_PAGE,"name":MAIN_ID,"displayName":"Visão geral","displayOption":"FitToPage","height":720,"width":1280,
        "objects":{"background":[{"properties":{
            "image":{"image":{"name":lit("'visao-geral-fundo'"),
                "url":{"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":"visao-geral-fundo"}}},
                "scaling":lit("'Fill'")}},
            "transparency":lit("0D")}}]}},indent=2,ensure_ascii=False))
    write_visual(CAPA_ID,visual(vid("capa-gif"),"image",0,0,1280,720,100,
        objects={"general":[{"properties":{"imageUrl":{"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":"capa-animada"}}}}}],
                 "imageScaling":[{"properties":{"imageScalingType":lit("'Fill'")}}]},vco=TRANSP))
    def hotspot(seed,x,y,w,h,link):
        vco=dict(TRANSP); vco["visualLink"]=[{"properties":link}]
        return visual(vid(seed),"shape",x,y,w,h,200,
            objects={"shape":[{"properties":{"tileShape":lit("'rectangle'")}}],
                     "fill":[{"properties":{"show":lit("false")}}],
                     "outline":[{"properties":{"show":lit("false")}}]},vco=vco)
    write_visual(CAPA_ID,hotspot("iniciar",840,609,267,67,
        {"show":lit("true"),"type":lit("'PageNavigation'"),"navigationSection":lit(f"'{MAIN_ID}'")}))
    write_visual(CAPA_ID,hotspot("linkedin-capa",487,623,200,47,
        {"show":lit("true"),"type":lit("'WebUrl'"),"webUrl":lit("'https://www.linkedin.com/in/anderson-eduardo-da-silva-prod'")}))
    for i,m in enumerate(["Receita","Margem","Ticket médio","Pedidos"]):
        x=264+i*252
        write_visual(MAIN_ID,visual(vid(f"card-{m}"),"cardVisual",x+14,162,214,42,300,
            query={"Data":{"projections":[proj("KPIs",m,"Measure")]}},
            objects={"value":[{"properties":{"fontSize":lit("26D"),"fontColor":color("#FFFFFF"),"bold":lit("true")}}],
                     "label":[{"properties":{"show":lit("false")}}],
                     "fillCustom":[{"properties":{"show":lit("false")}}],
                     "outline":[{"properties":{"show":lit("false")}}]},vco=TRANSP))
    axis={"labelColor":color("#CBD5E1"),"fontSize":lit("10D")}
    def chart(seed,vtype,x,y,w,h,ct,cc,mt,meas,fill):
        return visual(vid(seed),vtype,x,y,w,h,300,
            query={"Category":{"projections":[proj(ct,cc)]},"Y":{"projections":[proj(mt,meas,"Measure")]}},
            objects=({"dataPoint":[{"properties":{"fill":color(fill)}}],
                     "legend":[{"properties":{"show":lit("true"),"labelColor":color("#FFFFFF")}}],
                     "labels":[{"properties":{"show":lit("true"),"color":color("#FFFFFF"),"fontSize":lit("10D")}}]} if vtype=="donutChart" else
                     {"dataPoint":[{"properties":{"fill":color(fill)}}],
                     "categoryAxis":[{"properties":axis}],
                     "valueAxis":[{"properties":dict(axis,showAxisTitle=lit("false"))}],
                     "legend":[{"properties":{"show":lit("false")}}],
                     "labels":[{"properties":{"show":lit("true"),"color":color("#FFFFFF"),"fontSize":lit("10D")}}]}),vco=TRANSP)
    write_visual(MAIN_ID,chart("mensal","areaChart",282,314,464,144,"Mensal","Mes","Mensal","Receita mensal","#22D3EE"))
    write_visual(MAIN_ID,chart("segmento","donutChart",798,314,440,144,"Segmento","Segmento","Segmento","Receita por segmento","#22D3EE"))
    write_visual(MAIN_ID,chart("categoria","barChart",282,552,464,140,"Categoria","Categoria","Categoria","Receita por categoria","#FACC15"))
    write_visual(MAIN_ID,chart("produto","barChart",798,552,440,140,"Produto","Produto","Produto","Receita por produto","#22C55E"))
    write_visual(MAIN_ID,hotspot("linkedin-main",46,284,160,38,
        {"show":lit("true"),"type":lit("'WebUrl'"),"webUrl":lit("'https://www.linkedin.com/in/anderson-eduardo-da-silva-prod'")}))

if __name__=="__main__":
    build_model(); build_report()
    print(json.dumps(KPIS,indent=2,ensure_ascii=False))
