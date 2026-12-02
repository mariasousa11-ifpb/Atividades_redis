import fakeredis

# Conecta ao Redis em memória
r = fakeredis.FakeRedis(decode_responses=True)


def registrar_acesso(recurso: str) -> int:
    """Incrementa em 1 o contador de acessos de uma página ou recurso."""
    chave = f"acessos:{recurso}"
    # INCR cria a chave com valor 0 se não existir e soma 1 automaticamente
    return r.incr(chave)


def obter_total_acessos(recurso: str) -> int:
    """Consulta o total de acessos registrados para o recurso."""
    chave = f"acessos:{recurso}"
    total = r.get(chave)
    return int(total) if total else 0


# --- Exemplo de uso ---
if __name__ == "__main__":
    # Limpa contadores anteriores de teste
    r.delete("acessos:/home", "acessos:/produtos")

    # Simula acessos à página /home
    registrar_acesso("/home")
    registrar_acesso("/home")
    registrar_acesso("/home")

    # Simula acessos à página /produtos
    registrar_acesso("/produtos")
    registrar_acesso("/produtos")

    # Exibe os totais
    print(f"Total de acessos em /home: {obter_total_acessos('/home')}")
    print(f"Total de acessos em /produtos: {obter_total_acessos('/produtos')}")
    print(f"Total de acessos em /contato (nunca acessada): {obter_total_acessos('/contato')}")