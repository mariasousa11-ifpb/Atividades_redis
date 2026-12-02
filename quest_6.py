import fakeredis

# Conecta ao Redis em memória
r = fakeredis.FakeRedis(decode_responses=True)


def chaves_usuario(usuario_id: str) -> tuple[str, str]:
    return f"usuario:{usuario_id}:seguidores", f"usuario:{usuario_id}:seguindo"


def adicionar_seguidor(usuario_id: str, seguidor_id: str) -> None:
    chave_seguidores, _ = chaves_usuario(usuario_id)
    r.sadd(chave_seguidores, seguidor_id)


def remover_seguidor(usuario_id: str, seguidor_id: str) -> None:
    chave_seguidores, _ = chaves_usuario(usuario_id)
    r.srem(chave_seguidores, seguidor_id)


def seguir_usuario(usuario_id: str, alvo_id: str) -> None:
    _, chave_seguindo = chaves_usuario(usuario_id)
    r.sadd(chave_seguindo, alvo_id)


def deixar_de_seguir(usuario_id: str, alvo_id: str) -> None:
    _, chave_seguindo = chaves_usuario(usuario_id)
    r.srem(chave_seguindo, alvo_id)


# --- Exemplo de uso ---
if __name__ == "__main__":
    user = "lucas"
    chave_seguidores, chave_seguindo = chaves_usuario(user)

    # Limpa conjuntos anteriores de teste
    r.delete(chave_seguidores, chave_seguindo)

    # 1. Adicionar seguidores (quem segue o Lucas)
    for pessoa in ["ana", "bruno", "carla", "diego"]:
        adicionar_seguidor(user, pessoa)

    # 2. Adicionar seguindo (quem o Lucas segue)
    for pessoa in ["bruno", "carla", "elena", "fabio"]:
        seguir_usuario(user, pessoa)

    # Exemplo de remoção
    remover_seguidor(user, "diego")
    deixar_de_seguir(user, "fabio")

    print("Seguidores atuais:", r.smembers(chave_seguidores))
    print("Seguindo atualmente:", r.smembers(chave_seguindo))
    print("-" * 45)

    # 3. Amigos em comum / mútuos (Interseção: SINTER)
    amigos_em_comum = r.sinter(chave_seguidores, chave_seguindo)
    print("Amigos em comum (seguem e são seguidos):", amigos_em_comum)

    # 4. Todos os contatos únicos (União: SUNION)
    todos_contatos = r.sunion(chave_seguidores, chave_seguindo)
    print("Todos os contatos únicos:", todos_contatos)

    # 5. Quem você segue que não te segue de volta (Diferença: SDIFF)
    # Ordem importa: SDIFF(seguindo, seguidores) = está em 'seguindo' mas NÃO em 'seguidores'
    nao_seguem_de_volta = r.sdiff(chave_seguindo, chave_seguidores)
    print("Você segue, mas não te seguem de volta:", nao_seguem_de_volta)


    