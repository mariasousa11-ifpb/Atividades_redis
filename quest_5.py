import time
import fakeredis

# Conecta ao Redis em memória
r = fakeredis.FakeRedis(decode_responses=True)

LIMITE_REQUISICOES = 5
JANELA_SEGUNDOS = 60


def permitir_requisicao(usuario_id: str) -> tuple[bool, int]:
    """
    Verifica se o usuário pode fazer uma requisição dentro do limite por minuto.
    Retorna uma tupla: (permitido: bool, tempo_restante_segundos: int)
    """
    chave = f"rate_limit:{usuario_id}"

    # Incrementa o contador de requisições do usuário
    requisicoes_atuais = r.incr(chave)

    # Se for a primeira requisição da janela, define o tempo de expiração (TTL) de 60s
    if requisicoes_atuais == 1:
        r.expire(chave, JANELA_SEGUNDOS)

    # Consulta quanto tempo falta para a chave expirar
    tempo_restante = r.ttl(chave)

    if requisicoes_atuais > LIMITE_REQUISICOES:
        return False, tempo_restante

    return True, tempo_restante


# --- Exemplo de uso ---
if __name__ == "__main__":
    usuario = "cliente_42"
    r.delete(f"rate_limit:{usuario}")

    print(f"Simulando 7 requisições seguidas (limite = {LIMITE_REQUISICOES}/min):\n")

    for i in range(1, 8):
        permitido, ttl = permitir_requisicao(usuario)
        if permitido:
            print(f"Requisição #{i}: PERMITIDA (expira em {ttl}s)")
        else:
            print(f"Requisição #{i}: BLOQUEADA - Limite excedido! Aguarde {ttl}s.")

    # (Opcional) Teste rápido reduzindo o TTL para 2 segundos para ver o desbloqueio
    print("\nAjustando expiração para 2 segundos para simular a virada do tempo...")
    r.expire(f"rate_limit:{usuario}", 2)
    time.sleep(2.1)

    permitido, ttl = permitir_requisicao(usuario)
    print(f"Nova requisição após expirar: {'PERMITIDA' if permitido else 'BLOQUEADA'} (novo TTL: {ttl}s)")