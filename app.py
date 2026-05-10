def buscar_valor(ticker): 
    dados_mercado = {"PETR4": 35.50, "VALE3": 68.20, "ITUB4": 33.10}
    return dados_mercado.get(ticker.upper(), None)

if __name__ == "__main__":
    ticker = "PETR4"
    # Necessário mudar para não dar erro local, 
    # mas o teste vai quebrar de qualquer jeito.
    preco = buscar_valor(ticker) 
    print(f"Preço: {preco}")
        