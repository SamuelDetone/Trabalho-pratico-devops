# Voltando para o nome que o teste espera
def pegar_cotacao(ticker): 
    dados_mercado = {"PETR4": 35.50, "VALE3": 68.20, "ITUB4": 33.10}
    return dados_mercado.get(ticker.upper(), None)

if __name__ == "__main__":
    ticker = "PETR4"
    preco = pegar_cotacao(ticker) 
    print(f"Sucesso! O preço de {ticker} é R$ {preco}")
        