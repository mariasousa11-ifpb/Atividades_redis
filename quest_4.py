import fakeredis

# Conecta ao Redis em memória
r = fakeredis.FakeRedis(decode_responses=True)

CHAVE_ONLINE = "usuarios:online"


def conectar_usuario(usuario_id: str) -> None:
    """Adiciona o ID do usuário ao conjunto de usuários online (SADD)."""
    r.sadd(CHAVE_ONLINE, usuario_id)
    print(f"[+] Usuário {usuario_id} conectou.")


def desconectar_usuario(usuario_id: str) -> None:
    """Remove o ID do usuário do conjunto quando ele sair (SREM)."""
    r.srem(CHAVE_ONLINE, usuario_id)
    print(f"[-] Usuário {usuario_id} desconectou.")


def listar_online() -> set[str]:
    """Retorna todos os IDs conectados no momento (SMEMBERS)."""
    return r.smembers(CHAVE_ONLINE)


def esta_online(usuario_id: str) -> bool:
    """Verifica se um usuário específico está online (SISMEMBER)."""
    return bool(r.sismember(CHAVE_ONLINE, usuario_id))


# --- Exemplo de uso ---
if __name__ == "__main__":
    # Limpa o conjunto antes de testar
    r.delete(CHAVE_ONLINE)

    # 1. Usuários se conectam
    conectar_usuario("user_101")
    conectar_usuario("user_202")
    conectar_usuario("user_303")
    conectar_usuario("user_101")  # Mesmo ID repetido: o SET ignora duplicatas

    print("Online agora:", listar_online())
    print("Total online:", r.scard(CHAVE_ONLINE))

    # 2. Um usuário sai do sistema
    desconectar_usuario("user_202")

    # 3. Verificação final
    print("Online após saída:", listar_online())
    print("user_202 ainda está online?", esta_online("user_202"))
    print("user_303 ainda está online?", esta_online("user_303"))