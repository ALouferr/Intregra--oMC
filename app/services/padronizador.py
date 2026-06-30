padraoPedidos = {

    "data_emissao": [
        "DataEmissaoRps",
        "DataEmissao",
        "dhEmi",
        "dEmi",
        "dataEmissao",
        "emissao",
        "DataGeracao",
        "dataGeracaoXml",
        "dhRecbto",
        "dataHoraEmissao",
    ],

    "cnpj_Fornecedor": [  # CNPJ do emitente / prestador (quem emitiu o documento)
        "CNPJ",
        "Cnpj",
        "CpfCnpj",
        "emit_CNPJ",
        "Prestador_Cnpj",
        "IdentificacaoPrestador_CpfCnpj",
        "emitenteCnpj",
        "CnpjPrestador",
        "CNPJEmitente",
        "Emitente_CnpjCpf",
    ],

    "cnpj_INFO": [  # CNPJ do destinatário / tomador (quem recebeu)
        "CNPJDest",
        "dest_CNPJ",
        "Tomador_CpfCnpj",
        "IdentificacaoTomador_CpfCnpj",
        "destinatarioCnpj",
        "CnpjTomador",
        "CNPJDestinatario",
        "Destinatario_CnpjCpf",
        "tomador_Identificacao",
        "CnpjCliente",
    ],

    "natureza_operacao": [
        "natOp",
        "NaturezaOperacao",
        "naturezaOperacao",
        "DiscriminacaoServicos",
        "Discriminacao",
        "DescricaoServico",
        "tpServico",
        "CFOP",
        "ide_natOp",
        "OperacaoNatureza",
    ],

    "item": [
        "det",
        "prod",
        "xProd",
        "Itens",
        "ItemServico",
        "DiscriminacaoNFCom",
        "ItensServico",
        "Servico_Discriminacao",
        "infNFCom_det",
        "Produto_Descricao",
    ],

    "valor_total": [
        "vNF",
        "ValorTotal",
        "ValorServicos",
        "ValorLiquidoNfse",
        "vProd",
        "vTotalServicos",
        "Servico_Valores_ValorServicos",
        "ValorTotalNota",
        "vBC",
        "total_ICMSTot_vNF",
    ],

    "data_venc": [
        "dVenc",
        "DataVencimento",
        "vencimento",
        "dup_dVenc",
        "DataVencimentoRps",
        "VencimentoFatura",
        "DataLimitePagamento",
        "DataVencimentoTitulo",
        "dataVencimentoParcela",
        "PrazoPagamento",
    ],

    "impostos": [
        "imposto",
        "ICMS",
        "PIS",
        "COFINS",
        "ISS",
        "ValoresNfse_ValorIss",
        "Tributos",
        "ValorIss",
        "imp_ICMS_ICMS00_vICMS",
        "RetencaoTributos",
    ],

}

grupos = {

    







}

def padronizar_pedido(data: dict, padronizador: dict):
    
    padronizado = {}
    for chave_padrao, possiveis_chaves in padronizador.items():
        for chave in possiveis_chaves:
            if chave in data:
                padronizado[chave_padrao] = data[chave]
                break
    return padronizado