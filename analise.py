"""
Análises estatísticas com Pandas e NumPy sobre clientes.json e pedidos.json.
Cada função devolve dicionários/listas com tipos nativos do Python,
prontos para serem convertidos em JSON pela API.
"""
import json
import os

import numpy as np
import pandas as pd

PASTA = os.path.dirname(os.path.abspath(__file__))


def carregar_pedidos():
    """Lê pedidos.json e devolve um DataFrame com a data convertida."""
    with open(os.path.join(PASTA, "pedidos.json"), encoding="utf-8") as f:
        df = pd.DataFrame(json.load(f))
    df["data_hora"] = pd.to_datetime(df["data_hora"], format="%d/%m/%Y %H:%M:%S")
    return df


def resumo_vendas():
    """KPIs gerais: total vendido, nº de pedidos, ticket médio e estatísticas do valor dos pedidos."""
    df = carregar_pedidos()
    if df.empty:
        return {"total_vendido": 0, "pedidos": 0, "ticket_medio": 0}

    totais = df["total"].to_numpy()
    return {
        "total_vendido": round(float(totais.sum()), 2),
        "pedidos": int(len(df)),
        "ticket_medio": round(float(np.mean(totais)), 2),
        "mediana": round(float(np.median(totais)), 2),
        "desvio_padrao": round(float(np.std(totais)), 2),
        "p90": round(float(np.percentile(totais, 90)), 2),
        "por_tipo": {k: round(float(v), 2) for k, v in df.groupby("tipo")["total"].sum().items()},
    }


def vendas_por_unidade():
    """Faturamento, pedidos e ticket médio de cada unidade, da que mais vende para a que menos vende."""
    df = carregar_pedidos()
    if df.empty:
        return []
    tabela = (
        df.groupby("unidade")["total"]
        .agg(faturamento="sum", pedidos="count", ticket_medio="mean")
        .round(2)
        .sort_values("faturamento", ascending=False)
        .reset_index()
    )
    return [
        {
            "unidade": r.unidade,
            "faturamento": float(r.faturamento),
            "pedidos": int(r.pedidos),
            "ticket_medio": float(r.ticket_medio),
        }
        for r in tabela.itertuples()
    ]


def ranking_clientes(limite_vip=2000, top=10):
    """Top clientes por gasto total. Quem passa de `limite_vip` reais é VIP (np.where)."""
    pedidos = carregar_pedidos()
    if pedidos.empty:
        return []
    with open(os.path.join(PASTA, "clientes.json"), encoding="utf-8") as f:
        clientes = pd.DataFrame(json.load(f))

    gasto = pedidos.groupby("cpf_cliente")["total"].agg(gasto_total="sum", pedidos="count").reset_index()
    df = gasto.merge(clientes[["cpf", "nome", "bairro"]], left_on="cpf_cliente", right_on="cpf")
    df["nivel"] = np.where(df["gasto_total"] > limite_vip, "VIP", "Regular")
    df["gasto_total"] = df["gasto_total"].round(2)

    colunas = ["nome", "bairro", "pedidos", "gasto_total", "nivel"]
    return df.sort_values("gasto_total", ascending=False).head(top)[colunas].to_dict("records")


def combos_frequentes(top=10):
    """Retorna os pares de itens que mais saem juntos no mesmo pedido."""
    df = carregar_pedidos()
    if df.empty or "itens" not in df.columns:
        return []

    total_pedidos = int(len(df))
    linhas = df[["id", "itens"]].explode("itens").dropna(subset=["itens"])
    if linhas.empty:
        return []

    linhas["item"] = linhas["itens"].apply(lambda x: x.get("item") if isinstance(x, dict) else None)
    linhas = linhas.dropna(subset=["item"])[["id", "item"]].drop_duplicates()

    pares = linhas.merge(linhas, on="id", suffixes=("_1", "_2"))
    pares = pares[pares["item_1"] < pares["item_2"]]
    if pares.empty:
        return []

    ranking = (
        pares.groupby(["item_1", "item_2"], as_index=False)["id"]
        .count()
        .rename(columns={"id": "pedidos"})
        .sort_values(["pedidos", "item_1", "item_2"], ascending=[False, True, True])
        .head(top)
    )
    ranking["percentual"] = np.round((ranking["pedidos"].to_numpy() / total_pedidos) * 100, 1)

    return [
        {
            "item_1": str(r.item_1),
            "item_2": str(r.item_2),
            "pedidos": int(r.pedidos),
            "percentual": float(r.percentual),
        }
        for r in ranking.itertuples()
    ]


def clientes_inativos(dias=15, top=10):
    """Retorna os clientes que não fazem pedidos há pelo menos `dias` dias, ordenados por inatividade."""
    pedidos = carregar_pedidos()
    if pedidos.empty:
        return []

    caminho_clientes = os.path.join(PASTA, "clientes.json")
    if not os.path.exists(caminho_clientes):
        return []
    with open(caminho_clientes, encoding="utf-8") as f:
        clientes = pd.DataFrame(json.load(f))
    if clientes.empty:
        return []

    resumo = (
        pedidos.groupby("cpf_cliente")
        .agg(ultima_compra=("data_hora", "max"), pedidos=("total", "count"), gasto_total=("total", "sum"))
        .reset_index()
    )
    df = resumo.merge(
        clientes[["cpf", "nome", "telefone", "bairro", "aceita_promocoes"]],
        left_on="cpf_cliente",
        right_on="cpf",
    )
    if df.empty:
        return []

    referencia = pedidos["data_hora"].max()
    df["dias_inativo"] = (referencia - df["ultima_compra"]).dt.days
    df = df[df["dias_inativo"] >= dias]
    if df.empty:
        return []

    df["gasto_total"] = np.round(df["gasto_total"].to_numpy(), 2)
    df = df.sort_values(["dias_inativo", "gasto_total"], ascending=[False, False]).head(top)

    return [
        {
            "nome": str(r.nome),
            "telefone": str(r.telefone) if pd.notna(r.telefone) else "",
            "bairro": str(r.bairro) if pd.notna(r.bairro) else "",
            "dias_inativo": int(r.dias_inativo),
            "pedidos": int(r.pedidos),
            "gasto_total": float(r.gasto_total),
            "aceita_promocoes": bool(r.aceita_promocoes),
        }
        for r in df.itertuples()
    ]


def vendas_por_dia():
    """Faturamento, pedidos e ticket médio dia a dia, em ordem cronológica."""
    df = carregar_pedidos()
    if df.empty:
        return []

    df["data"] = df["data_hora"].dt.normalize()
    tabela = (
        df.groupby("data", as_index=False)["total"]
        .agg(faturamento="sum", pedidos="count", ticket_medio="mean")
        .sort_values("data", ascending=True)
    )
    tabela["faturamento"] = np.round(tabela["faturamento"].to_numpy(), 2)
    tabela["ticket_medio"] = np.round(tabela["ticket_medio"].to_numpy(), 2)

    return [
        {
            "data": r.data.strftime("%d/%m/%Y"),
            "faturamento": float(r.faturamento),
            "pedidos": int(r.pedidos),
            "ticket_medio": float(r.ticket_medio),
        }
        for r in tabela.itertuples()
    ]


if __name__ == "__main__":
    print(json.dumps(resumo_vendas(), ensure_ascii=False, indent=2))
    print(json.dumps(vendas_por_unidade(), ensure_ascii=False, indent=2))
    print(json.dumps(vendas_por_dia(), ensure_ascii=False, indent=2))
    print(json.dumps(ranking_clientes(), ensure_ascii=False, indent=2, default=int))
    print(json.dumps(combos_frequentes(), ensure_ascii=False, indent=2))
    print(json.dumps(clientes_inativos(), ensure_ascii=False, indent=2))
